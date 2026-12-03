"""
Religion in Germany, 2036 - believing, belonging, practice. West and East analysed separately.
Data: EVS Trend File 1981-2017 (ZA7503, v3.0.0), Germany, 5 waves (1981, 1990, 1999, 2008, 2017).
East Germany is only in the sample from 1990; Berlin is excluded (mixed, tiny samples).

Run:  python analysis.py path/to/ZA7503_v3-0-0.dta
"""
import sys, warnings
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

DTA = sys.argv[1] if len(sys.argv) > 1 else "ZA7503_v3-0-0.dta"
OUT = "results"
RNG = np.random.default_rng(2036)
N_BOOT = 300
SHARE_EAST = 0.19      # assumption: East ~ 19% of the German adult population (used only for the "Germany total" line)

# ------------------------------------------------------------ 1. data
USE = ["S003", "S020", "S017", "X002", "X048_EVS", "X048H_N1", "x048a_n1", "F050", "F024", "F028"]
df = pd.read_stata(DTA, columns=USE, convert_categoricals=False)
de = df[df.S003 == 276].rename(columns={"S020": "year", "S017": "w", "X002": "birth"}).copy()
de = de[de.birth > 1800]

# West / East / Berlin: old regional codes (1981-1999) and NUTS-1 codes (2008: x048a_n1, 2017: X048H_N1)
reg = pd.to_numeric(de.X048_EVS, errors="coerce")
nuts = de.X048H_N1.astype(str).where(de.X048H_N1.astype(str).str.startswith("DE"), de.x048a_n1.astype(str))
west = reg.isin(list(range(276001, 276011)) + [276017, 276018, 276019]) | \
       nuts.isin(["DE1", "DE2", "DE5", "DE6", "DE7", "DE9", "DEA", "DEB", "DEC", "DEF"])
east = reg.isin([276012, 276013, 276014, 276015, 276016] + list(range(276020, 276035))) | \
       nuts.isin(["DE4", "DE8", "DED", "DEE", "DEG"])
de["area"] = np.select([west, east], ["West", "East"], "Other")   # "Other" = Berlin (dropped)
de = de[de.area != "Other"]

de["believing"] = de.F050.where(de.F050.isin([0, 1]))
de["belonging"] = de.F024.where(de.F024.isin([0, 1]))
de["practice"] = np.where(de.F028.between(1, 8), de.F028.isin([1, 2, 3]).astype(float), np.nan)
DIMS = ["believing", "belonging", "practice"]
LABEL = {"believing": "Believes in God", "belonging": "Belongs to a denomination",
         "practice": "Attends services at least monthly"}
names = ["<1930", "1930-39", "1940-49", "1950-59", "1960-69", "1970-79", "1980+"]
de["cohort"] = pd.cut(de.birth, [1800, 1930, 1940, 1950, 1960, 1970, 1980, 2100], labels=names, right=False)
LAST = 2017


def wmean(g, v):
    g = g[[v, "w"]].dropna()
    return np.average(g[v], weights=g.w) * 100 if len(g) else np.nan


# ------------------------------------------------------------ 2. descriptive tables
tabs, coh_rows = [], []
for a in ["West", "East"]:
    d_a = de[de.area == a]
    t = pd.DataFrame({d: d_a.groupby("year").apply(lambda g: wmean(g, d)) for d in DIMS}).round(1)
    t.insert(0, "area", a); t["n"] = d_a.groupby("year").size()
    tabs.append(t.reset_index())
    for d in DIMS:
        x = d_a.groupby(["cohort", "year"], observed=True).apply(
            lambda g: pd.Series({"pct": wmean(g, d), "n": g[d].notna().sum()})).reset_index()
        x["dimension"], x["area"] = d, a
        x.loc[x.n < 30, "pct"] = np.nan
        coh_rows.append(x)
by_wave = pd.concat(tabs); by_wave.to_csv(f"{OUT}/table_by_wave.csv", index=False)
by_cohort = pd.concat(coh_rows); by_cohort.round(1).to_csv(f"{OUT}/table_by_cohort_wave.csv", index=False)
print(by_wave.to_string(index=False))

# ------------------------------------------------------------ 3. model
def design(birth, year):
    return np.column_stack([(np.asarray(birth) - 1955) / 10, (np.asarray(year) - 2000) / 10])


def fit(data, d, period=True):
    x = data[["birth", "year", d, "w"]].dropna()
    X = design(x.birth, x.year)[:, :(2 if period else 1)]
    m = LogisticRegression(penalty=None, max_iter=500).fit(X, x[d].astype(int), sample_weight=x.w)
    return m, period


def predict(model, birth, year, w):
    m, p = model
    X = design(birth, np.full(len(birth), year))[:, :(2 if p else 1)]
    return np.average(m.predict_proba(X)[:, 1], weights=w) * 100


def composition(data, Y):
    """Adults (18-90) in year Y, built from the last wave; unborn cohorts get the average size of the youngest 10 sampled cohorts."""
    cnt = data[data.year == LAST].groupby("birth").w.sum()
    c = cnt[(cnt.index >= Y - 90) & (cnt.index <= Y - 18)]
    young = cnt[cnt.index >= cnt.index.max() - 9].mean()
    new = pd.Series({b: young for b in range(cnt.index.max() + 1, Y - 17)}, dtype=float)
    c = pd.concat([c, new])
    return c.index.values, c.values


def comp_wave(data, y):
    g = data[data.year == y]
    return g.birth.values, g.w.values


# ------------------------------------------------------------ 4. back-cast
bc = []
tests = {"West": [(2008, [1981, 1990, 1999]), (2017, [1981, 1990, 1999, 2008])],
         "East": [(2017, [1990, 1999, 2008])]}
for a, lst in tests.items():
    d_a = de[de.area == a]
    for target, tw in lst:
        b_t, w_t = comp_wave(d_a, target)
        for d in DIMS:
            act = wmean(d_a[d_a.year == target], d)
            naive = wmean(d_a[d_a.year == tw[-1]], d)
            full = predict(fit(d_a[d_a.year.isin(tw)], d, True), b_t, target, w_t)
            coh = predict(fit(d_a[d_a.year.isin(tw)], d, False), b_t, target, w_t)
            bc.append(dict(area=a, target_wave=target, trained_on="-".join(map(str, [tw[0], tw[-1]])), dimension=d,
                           actual=act, naive_last_wave=naive, model_cohort_only=coh, model_cohort_plus_period=full,
                           err_naive=naive - act, err_cohort_only=coh - act, err_full=full - act))
bc = pd.DataFrame(bc).round(1); bc.to_csv(f"{OUT}/backcast.csv", index=False)
print("\nBack-cast (pp, + = over-prediction)\n", bc[["area", "target_wave", "dimension", "actual", "err_naive",
                                                    "err_cohort_only", "err_full"]].to_string(index=False))

# ------------------------------------------------------------ 5. forecast with range
# Range = central +/- 1.645 * sqrt(sd_bootstrap^2 + sd_model^2)  (90% band), then widened to include the
# "cohort replacement only" scenario and clipped to 0-100.
#   sd_bootstrap: sampling uncertainty (300 bootstrap fits).
#   sd_model:     RMSE of the back-cast errors of the same dimension (West and East pooled, 3 tests each dimension),
#                 scaled by sqrt(horizon / 9): back-casts looked 9 years ahead, forecasts look 10 (2027) or 19 (2036) years ahead.
# This is an assumption-based allowance for model error, not a formal confidence interval.
RMSE = bc.groupby("dimension").err_full.apply(lambda e: float(np.sqrt((e ** 2).mean())))
print("\nBack-cast RMSE by dimension (pp):", RMSE.round(1).to_dict())
Z = 1.645


def model_sd(d, Y):
    return RMSE[d] * np.sqrt((Y - LAST) / 9)

YEARS = [1981, 1990, 1999, 2008, 2017, 2027, 2036]
fit_rows, fc_rows = [], []
boot = {(a, d, Y): [] for a in ["West", "East"] for d in DIMS for Y in (2027, 2036)}
for a in ["West", "East"]:
    d_a = de[de.area == a]
    waves = sorted(d_a.year.unique())
    for d in DIMS:
        mf, mc = fit(d_a, d, True), fit(d_a, d, False)
        for Y in YEARS:
            if Y <= LAST and Y not in waves:
                continue
            b, w = comp_wave(d_a, Y) if Y <= LAST else composition(d_a, Y)
            fit_rows.append(dict(area=a, dimension=d, year=Y, model_full=predict(mf, b, Y, w),
                                 model_cohort_only=predict(mc, b, Y, w)))
        for _ in range(N_BOOT):
            idx = np.concatenate([RNG.choice(g.index.values, len(g)) for _, g in d_a.groupby("year")])
            m_b = fit(d_a.loc[idx], d, True)
            for Y in (2027, 2036):
                b, w = composition(d_a, Y)
                boot[(a, d, Y)].append(predict(m_b, b, Y, w))
fit_df = pd.DataFrame(fit_rows)
for a in ["West", "East"]:
    for d in DIMS:
        for Y in (2027, 2036):
            arr = np.array(boot[(a, d, Y)])
            r = fit_df[(fit_df.area == a) & (fit_df.dimension == d) & (fit_df.year == Y)].iloc[0]
            lo, hi = np.percentile(arr, [5, 95])
            sd = float(np.sqrt(arr.std() ** 2 + model_sd(d, Y) ** 2))
            wide_lo, wide_hi = r.model_full - Z * sd, r.model_full + Z * sd
            fc_rows.append(dict(area=a, dimension=d, year=Y, central=r.model_full, cohort_only=r.model_cohort_only,
                                boot_5=lo, boot_95=hi, sd_boot=arr.std(), sd_model=model_sd(d, Y),
                                core_low=min(lo, r.model_cohort_only), core_high=max(hi, r.model_cohort_only),
                                range_low=max(0, min(wide_lo, r.model_cohort_only)),
                                range_high=min(100, max(wide_hi, r.model_cohort_only))))
fc = pd.DataFrame(fc_rows)
# Germany total = weighted mix of West and East (bootstrap draws mixed draw by draw)
for d in DIMS:
    for Y in (2027, 2036):
        a_w, a_e = np.array(boot[("West", d, Y)]), np.array(boot[("East", d, Y)])
        mix = (1 - SHARE_EAST) * a_w + SHARE_EAST * a_e
        w_, e_ = [fc[(fc.area == x) & (fc.dimension == d) & (fc.year == Y)].iloc[0] for x in ("West", "East")]
        co = (1 - SHARE_EAST) * w_.cohort_only + SHARE_EAST * e_.cohort_only
        ce = (1 - SHARE_EAST) * w_.central + SHARE_EAST * e_.central
        lo, hi = np.percentile(mix, [5, 95])
        sdm = (1 - SHARE_EAST) * model_sd(d, Y) + SHARE_EAST * model_sd(d, Y)   # same allowance for both parts (errors assumed fully correlated)
        sd = float(np.sqrt(mix.std() ** 2 + sdm ** 2))
        fc = pd.concat([fc, pd.DataFrame([dict(area="Germany (mix)", dimension=d, year=Y, central=ce, cohort_only=co,
                                               boot_5=lo, boot_95=hi, sd_boot=mix.std(), sd_model=sdm,
                                               core_low=min(lo, co), core_high=max(hi, co),
                                               range_low=max(0, min(ce - Z * sd, co)),
                                               range_high=min(100, max(ce + Z * sd, co)))])])
fc = fc.round(1); fc.to_csv(f"{OUT}/forecast_2027_2036.csv", index=False)
fit_df.round(1).to_csv(f"{OUT}/model_fit_all_years.csv", index=False)
print("\nForecast (%)\n", fc.to_string(index=False))

# ------------------------------------------------------------ 6. charts
cmap = plt.get_cmap("viridis")
for a in ["West", "East"]:
    for d in DIMS:
        fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
        t = by_cohort[(by_cohort.dimension == d) & (by_cohort.area == a)]
        for i, c in enumerate(names):
            tt = t[t.cohort == c].dropna(subset=["pct"])
            if len(tt):
                ax[0].plot(tt.year, tt.pct, marker="o", color=cmap(i / 6), label=c)
        ax[0].set(title=f"{a} Germany - {LABEL[d]}: by cohort", xlabel="Survey year", ylabel="%", ylim=(0, 100))
        ax[0].legend(fontsize=8, title="Born")
        obs = by_wave[by_wave.area == a]
        ax[1].plot(obs.year, obs[d], "ko", label="Observed (EVS)")
        f = fit_df[(fit_df.area == a) & (fit_df.dimension == d)]
        ax[1].plot(f.year, f.model_full, "-", color="tab:blue", label="Model (cohort + period)")
        ax[1].plot(f.year, f.model_cohort_only, "--", color="tab:orange", label="Cohort replacement only")
        r = fc[(fc.area == a) & (fc.dimension == d)]
        ax[1].fill_between(r.year, r.range_low, r.range_high, color="tab:blue", alpha=0.12, label="Full range (with model error)")
        ax[1].fill_between(r.year, r.core_low, r.core_high, color="tab:blue", alpha=0.3, label="Core range (sampling + scenario)")
        ax[1].set(title=f"{a} Germany - forecast to 2036", xlabel="Year", ylabel="%", ylim=(0, 100))
        ax[1].legend(fontsize=8)
        plt.tight_layout(); plt.savefig(f"{OUT}/chart_{a.lower()}_{d}.png", dpi=150); plt.close()
print("Done.")
