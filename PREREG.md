# PREREG: Bitcoin downside-protection study

Local protocol freeze, generated at 2026-10-21T22:43:58.776440+00:00 by `phase1_reports.py`. Binding design: `astra_design.md`, SHA-256 `09d86bfa48e8343c8e7081db879fd384c6e4ce013a037afc68a981dd6f0d6cc7`. This is a local preregistration artifact, not a claim of registration with an external registry. Phase-one eligibility and availability have been inspected; no strategy residual loss, hedge payoff, post-acquisition target-breach frequency, performance ranking or outcome-dependent statistic has been calculated by this phase. Existing historical paths and prior descriptive archive results were already available, so all historical analyses remain exploratory.

The following economic definitions and thresholds from the binding design are adopted without alteration. The design's prospective wording is now frozen by this document; the operational rules below specify how it will be implemented. All deviations required by availability evidence are logged in `PREREG_CHANGES.md`. Later amendments must be dated, justified, and distinguish prospective from already-observed cohorts.

**1. Define two primary hedging problems and one extension.**

Let the investor hold \(q\) BTC, worth \(V_0=qS_0\). Use \(V_0=\$100,000\) as the primary size, with \(\$10,000\) and \(\$1\text{ million}\) capacity sensitivities. Fix \(K=0.90S_0\), a lower spread strike \(K_L=0.80S_0\), and a contingent liability \(X=0.10V_0\).

Here \(S_t\) is the investor’s specified BTC valuation source in USD. Contract settlement references remain separate.

| Problem | Loss functional | Natural hedge and remaining exposure |
|---|---|---|
| **Terminal capital floor** | \(L_T=q(K-S_T)^+\). The holder needs at least \(qK\) at horizon \(T\). | A \(q\)-BTC put at \(K,T\), with matching reference and currency, covers the shortfall. A \(K/K_L\) put spread covers only \(q\min((K-S_T)^+,K-K_L)\), leaving \(q(K_L-S_T)^+\). A touch claim can pay after a rebound and underpay a deep crash. |
| **Cash liability following a barrier breach** | \(\tau_K=\inf\{t\ge t_0:S_t\le K\}\); \(L_J=X\,1\{\tau_K\le T\}\), payable at \(\tau_K+\delta\). Primary deadline: \(\delta=60\) minutes. | A matching touch claim naturally hedges the **event and amount**. It hedges the cash deadline only if proceeds are accessible by then. A put’s liquidation value at the breach is uncertain; a short opened at the breach has not earned the already-incurred \(X\). |
| **Intramonth trailing-floor breach — extension** | \(M_t=\sup_{u\in[t_0,t]}S_u\); \(L_D=\sup_{t\le T}q[(1-d)M_t-S_t]^+\), with \(d=10\%\). | A dynamic hedge can limit subsequent losses, but stop execution leaves gaps and latency exposure. Static puts and fixed-barrier touch claims do not follow a rising high-water mark. |

For the second problem, distinguish **compensation after liquidation** from **preventing liquidation**. A contractual entitlement that settles tomorrow does not meet a cash call today. A prefunded bridge facility is a separate strategy with explicit cost and capacity.

Let \(G_j(t)\) be strategy \(j\)’s gross hedge proceeds or realizable liquidation value, and \(C_j(t)\) its accumulated premium, fees, financing and net funding costs. Define the terminal residual correctly as

\[
R^T_j=\big[qK-qS_T-G_j(T)+C_j(T)\big]^+.
\]

Do **not** substitute \([L_T-G_j+C_j]^+\): that can count a short-perp loss on a rally while ignoring the corresponding BTC appreciation.

For the contingent liability, measure the earmarked cash deficit at its deadline:

\[
R^J_j=
\big[X-G^{\mathrm{available}}_j(\tau_K+\delta)
+C_j(\tau_K+\delta)\big]^+
\quad\text{when }\tau_K\le T.
\]

Also report full portfolio wealth in every state, including states without a breach.

“Cost” and “effectiveness” should have separate columns:

- **Acquisition cost:** premium or spread debit, entry fees and currency conversion.
- **Lifecycle cost:** acquisition plus exit/settlement fees, financing and realized funding. Funding receipts can make this negative; that does not make the hedge free.
- **Capital requirement:** initial collateral and maximum additional cash demand. Posted principal is not itself an expense.
- **Protection:** mean residual loss, probability \(R_j>1\%V_0\), and cash available by the liability deadline.
- **Upside retained:** terminal portfolio wealth on rising paths. A full short can protect a floor while sacrificing the BTC investment’s upside.
- **Cost per expected covered dollar:** \(E[C_j]/E[Q_j]\), where \(Q_j\) is the positive reduction in the relevant loss before costs. Use a ratio of expectations, not an average of per-path ratios. Report it as undefined when covered loss is zero.

Expected-loss denominators require a stated **physical distribution**. Option-implied risk-neutral probabilities are not automatically the investor’s expected loss probabilities. Historical sample averages and model-based forecasts must carry different labels.

**2. Freeze the policy and tests before replaying outcomes.**

I recommend the **15th at 00:00 UTC** as the primary acquisition schedule. Month-start acquisition remains a secondary availability experiment. The feasibility audit below explains this choice.

Use \(S_0\) from the last completed minute before acquisition; reset barriers relative to that entry price. Let \(T\) be midnight in `America/New_York` ending the named month, converted with daylight-saving rules. Preserve each contract’s exact final observation convention.

The current `cycles.csv` instead uses UTC month-end and month-start barriers for both entries. It is an input table, not the final strategy specification.

Freeze these additional choices:

- Closest listed strike within **2% of \(S_0\)** of the target; ties select the higher strike. Publish the actual mismatch.
- Instruments must have been tradable at acquisition. Already-triggered touch contracts are ineligible.
- Buy-and-hold put; same-expiry put spread; fixed touch position paying approximately \(X\); full \(q\)-BTC short; and one fixed-barrier stop-short.
- The stop-short opens once, after the first completed minute close at or below \(K\), and stays open until \(T\). No optimized re-entry or whipsaw rule.
- Same initial endowment: BTC plus a **25% \(V_0\)** cash reserve for every strategy; unused reserve earns the same benchmark return. No implicit cross-venue collateral netting.
- Primary comparison uses marketable orders. No assumed maker fills or rewards.
- Hold acquired instruments in the observation universe through exit and settlement, even if they leave the collector’s normal strike band.

These are **proposed preregistration terms**, not a claim that registration has already occurred.

| Test | Estimand and fixed economically meaningful threshold | Status |
|---|---|---|
| **Acquisition feasibility** | For each standardized hedge, probability that displayed depth supports at least **99%** of its required quantity, with acquisition outlay no more than **1% \(V_0\)** and collateral within the reserve. Test whether that probability exceeds **80%**. Report premium and depth failure separately. | Confirmatory on future scheduled acquisition observations. This tests acquisition affordability, not future all-in funding cost. |
| **Terminal protection advantage** | Paired mean \(\Delta_T=E[(R^T_{\mathrm{touch}}-R^T_{\mathrm{put}})/V_0]\). Test whether the put’s advantage exceeds **0.5 percentage points of initial BTC value**. Primary pair: Polymarket versus Deribit. | Confirmatory for future completed paths; historical replay exploratory. This compares the stated portfolios, not equivalent claims. |
| **Timely event protection advantage** | Conditional on a target breach, \(\Delta_J=E[(R^J_{\mathrm{put}}-R^J_{\mathrm{touch}})/X\mid\tau_K\le T]\). Test whether the touch strategy’s advantage exceeds **10% of the liability**. | Confirmatory only with deadline-specific liquidation/redemption evidence. Fewer than **five distinct breached months**: insufficient evidence, regardless of point estimate. |
| **Settlement-reference failure** | Probability that the target source triggers but the purchased event contract does not pay, evaluated at the specified barrier/window. Test whether the false-negative probability exceeds **5%**. | Prospective confirmatory after rule validation. Historical actual-outcome comparison exploratory; source attribution requires reference data. |

Use a fixed **November 2026–October 2027 acquisition cohort**, with its last settlements observed afterward. Do not stop when a result becomes significant. Apply Holm adjustment at familywise 5% to the prespecified primary claims; report effect sizes and intervals even when inconclusive.

For book observations, require request duration ≤5 seconds and cross-leg observation skew ≤5 seconds. Report 30-second skew as a sensitivity. A separate execution scenario uses the next minute’s observed book; it is a latency stress, not an observed fill.

Three distinctions matter:

1. Historical traded-price analyses are exploratory.
2. June–October 2026 Tardis books remain **retrospective**, even if downloaded after registration: their underlying BTC paths are already known.
3. Future Tardis first-of-month observations can contribute to the prospective secondary cohort. Books alone cannot establish realized fills.

Variance reduction and ES belong in the descriptive results. With this sample, they should not carry the main confirmatory claim.


## Frozen operational definitions

### Eligibility and clocks

Use the schedule, nearest-strike rule, tie rule and reserve specified above. Event candidates must be order-accepting and untouched; use Polymarket `acceptingOrdersTimestamp`, not creation. Check the entire contract observation window strictly before acquisition, with the correct source and comparator. Do not pick using future settlement or trading activity. Any unknown rule, opening or touch state fails certified eligibility. Deribit uses the earliest expiry at or after the Eastern horizon that was listed at acquisition; both spread legs use that expiry. Temporary suspension data is an availability requirement for executable claims, even when the historical catalog supports nominal listing eligibility.

The selected strike is permitted to differ from the ideal objective barrier within the stated tolerance; report signed mismatch divided by entry spot. Do not redefine the investor's ideal floor or breach trigger to erase that mismatch. Contract windows, reference sources, strict versus inclusive comparisons, creation-conditioned windows and final observation conventions remain separate from the investor objective.

The target process for minute-data implementation is based on completed Binance minutes: use minute lows for fixed-barrier touch detection, the first observed breach minute's end as the operational breach time, and completed closes for the stop signal. A crossing within that minute is interval-censored; deadline calculations must report the uncertainty interval from its start to its end. The exact continuous-time breach remains a conceptual estimand, not an observed timestamp. Month-end terminal mark is the last completed minute close before the Eastern horizon, never the month's low. Minute boundaries are explicit and daylight-saving conversions use `America/New_York`.

Eligibility uses the required BTCUSDT numeric spot quote. This does not establish USD equivalence. The binding economic objectives remain USD-valued. A USD implementation requires timestamped conversion evidence for USDT, USDC and BTC cash flows, side-aware conversion costs and a fixed source mapping recorded before replay. Until that evidence is available, any parity-based arithmetic must be labeled an idealized USD-equivalent scenario, not the primary empirical USD result. No such arithmetic was performed in this phase.

### Strategies, portfolio accounting and execution

Buy-and-hold the selected q-BTC put; construct the same-expiry q-BTC long-upper/short-lower put spread; acquire approximately X dollars of **gross** event payout; open a full q-BTC short; or open a single stop-short once after the first completed close at or below the ideal K. Hold the short until T. No optimized stop reset, re-entry or barrier. Controls are unhedged BTC with the same reserve and full spot sale to cash. A bridge facility is a separately funded and priced extension, never implicit cash.

Round quantities using recorded venue lot rules, retain actual executed exposure and residual mismatch, and do not infer a filled order from a trade print. Walk asks for purchases and bids for sales; close shorts at asks. Include actual fees, fee rounding, conversion, financing and signed funding. The spread needs contemporaneous long-ask/short-bid or a documented combo quote; otherwise label sequential-leg exposure explicitly. Capture both legs even after they leave a normal collection band. If option expiry exceeds T, liquidate at the observed bid at T; later intrinsic value cannot replace that bid. Inverse BTC option cash flows and delivery TWAP remain in their native currency until the stated conversion transaction.

The quoted acquisition-feasibility criterion is assessed at the actual entry decision: scheduled entry for static strategies, the trigger-time entry for a stop-short. No-trigger months are not automatic stop-acquisition successes. Lack of listing is a feasibility failure; an outage is missing evidence, with best/worst availability bounds, never silently coded success. Report conditional purchasability and the implementable policy that stays unhedged when the specified acquisition cannot be made. Partial positions and any reserve breach are reported explicitly. Collateral principal is not cost; additional margin demands, liquidation and observed ADL are separate outcomes. Do not net collateral across venues.

The common unused cash-reserve benchmark is zero nominal accrual for the baseline accounting convention; this does not imply zero financing costs or free borrowing. If an empirical interest-accrual sensitivity is added it must use the same dated benchmark for every strategy and be labeled a sensitivity. The main R formulas exclude unused reserve as hedge proceeds; total portfolio wealth includes that common reserve. Paying a cash call from a separately modeled reserve/bridge is reported distinctly from timely hedge proceeds, preventing double counting.

Book-quality gates concern contemporaneous acquisition captures, not the speed of downloading a historical file. Require the stated request-duration and cross-leg-skew limits; preserve exchange and capture clocks. The wider-skew and next-minute-book scenarios are sensitivities, not observed fills. Exhausted captured depth leaves remaining cost unidentified. Historical first-minute prints and first-day availability are separate exploratory diagnostics, not executable quotes or permission to move acquisition time.

### Confirmatory tests and inference

Inference unit: calendar month. The primary schedule and primary size alone enter the main claims. Keep all barriers, strategies and secondary entries within the same month cluster. Primary economic hypotheses are one-sided against the economically meaningful thresholds in the adopted table; publish effects and intervals even when no null is rejected. Conditional cash-deadline inference requires the minimum distinct breached-month count already specified. Kalshi is gated out of mechanical estimation while rules remain unresolved; its prespecified test slots are untestable, not dropped to improve multiplicity adjustment.

The primary family comprises acquisition feasibility for each of the prespecified venue/strategy pairs (Polymarket touch, Kalshi touch, Deribit put, Deribit spread, Hyperliquid full short, Hyperliquid stop-short), terminal PM-versus-Deribit protection advantage, timely PM-versus-Deribit event protection advantage, and PM settlement-reference false negatives. Apply Holm to this full family at the adopted familywise level; assign untestable claims a p-value of one for adjustment and label their estimates unavailable. Additional venue comparisons, the secondary schedule, capacity sizes and trailing-floor extension are descriptive or exploratory.

For binary acquisition and reference-failure tests, use one-sided exact binomial tests at the stated null probabilities and exact binomial intervals. Reference false negatives are conditional on a target-source trigger under the purchased contract's barrier and window. For paired monthly mean advantages, use one-sided paired Student t tests against the stated mean thresholds, with two-sided Student t confidence intervals. State the small-sample and monthly-independence assumptions, and do not interpret a zero-variance or insufficient-pair calculation as proof: such tests are unavailable. Do not pool strikes or entry dates to enlarge the sample.

Report every month and leave-one-month-out estimates. Prespecify a contiguous-calendar-month moving-block bootstrap sensitivity with block length three, ten thousand replicates and random seed two; blocks may not bridge missing calendar months. Bootstrap sensitivity is descriptive, carries no additional rejection rule, and is unavailable when the required contiguous blocks do not exist. Variance reduction and expected shortfall remain descriptive; publish worst-month and worst-three-month losses and label tail estimates fragile. Historical averages define an empirical physical distribution, not a risk-neutral distribution or an independently calibrated forecast. Cost per covered dollar is a ratio of expectations; a zero covered-loss denominator is undefined.

### Fixed sensitivities and identification gates

Retain the design's event-share friction grid of 0, 1, 3 and 5 cents and option/perp transaction grid of 0, 5, 25 and 100 basis points of underlying notional. They are declared execution stresses, not empirical bounds. Also retain the wider-skew and next-minute-book latency stress and the stated capacity sizes. Scenario-library mechanisms are rebound after touch, persistent crash, gap through barrier, source-only wick and rally-before-crash. Scenario paths and code must be fixed and versioned before running them; simulated paths do not add historical observations.

- Without synchronized depth, kill the full historical executable-cost claim; retain explicitly labeled trade-based exploration.
- Exclude unresolved Kalshi rule versions from mechanical matching. A separately labeled actual-settlement audit may be performed only after this freeze.
- Without timely cash-access or executable liquidation evidence, kill the liquidity-at-breach claim; eventual compensation is a distinct analysis.
- Without actual perp execution/mark/index paths, funding and dated margin inputs around triggers, kill the empirical stop-strategy claim. A spot-only calculation is idealized.
- If fewer than eight completed common monthly paths survive objective rules and all required entry/exit pricing evidence, drop the workshop's paired performance ranking; keep availability and payoff mechanisms or postpone. A listing-eligible month does not by itself pass this gate.
- Never infer a missing option exit from later intrinsic value; acquisition-cost and modeled-terminal analyses must remain separate if exit evidence is sparse.
- Without BRTI history, drop causal settlement-source attribution. Observed outcome disagreement can remain, with its cause unidentified.

No direction of performance, no observed breaches, expensive protection, or inconclusive significance is a kill condition. The prospective acquisition cohort and follow-through settlements remain exactly as adopted above. No significance-driven early stopping or cohort replacement. Future first-of-month Tardis observations contribute only to the secondary cohort. The completed retrospective pilot does not become prospective because it was downloaded after this freeze. Collection continuity, permission to extend any remote collector, and retention through settlement must be established separately; no remote deployment was authorized or changed here.
