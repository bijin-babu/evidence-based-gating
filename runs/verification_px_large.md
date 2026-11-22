# Verification of run 'px_large'


## UC1 baseline
  OK    baseline: 150 resource folders (expected 150)
  OK    baseline: all files present
  OK    baseline: no API-error results
  OK    baseline: every original.yaml parses
  OK    baseline: no duplicate rows in the scoring file
  OK    baseline: scoring file covers exactly the result folders
  OK    baseline: every harmful resource is an accepted one (61/61)
  OK    baseline: fixed_pct recount 78.7 vs reported 78.7
  OK    baseline: harmful recount 61 vs reported 61
  OK    baseline: deferred recount 0 vs reported 0
  OK    baseline: safe_pct recount 54.7 vs reported 54.7
  OK    baseline: harm_among_acc recount 40.7 vs reported 40.7

## UC2 checkov_only
  OK    checkov_only: 150 resource folders (expected 150)
  OK    checkov_only: all files present
  OK    checkov_only: no API-error results
  OK    checkov_only: every original.yaml parses
  OK    checkov_only: loop folders 150 = gated folders 150
  OK    checkov_only: no duplicate rows in the scoring file
  OK    checkov_only: scoring file covers exactly the result folders
  OK    checkov_only: every harmful resource is an accepted one (55/55)
  OK    checkov_only: ACCEPT/DEFER on disk matches the scoring file
  OK    checkov_only: fixed_pct recount 67.2 vs reported 67.2
  OK    checkov_only: harmful recount 55 vs reported 55
  OK    checkov_only: deferred recount 33 vs reported 33
  OK    checkov_only: harm_among_acc recount 47.0 vs reported 47.0

## UC3 together
  OK    together: 150 resource folders (expected 150)
  OK    together: all files present
  OK    together: no API-error results
  OK    together: every original.yaml parses
  OK    together: loop folders 150 = gated folders 150
  OK    together: no duplicate rows in the scoring file
  OK    together: scoring file covers exactly the result folders
  OK    together: every harmful resource is an accepted one (29/29)
  OK    together: ACCEPT/DEFER on disk matches the scoring file
  OK    together: fixed_pct recount 31.9 vs reported 31.9
  OK    together: harmful recount 29 vs reported 29
  OK    together: deferred recount 84 vs reported 84
  OK    together: harm_among_acc recount 43.9 vs reported 43.9

## UC4 chain
  OK    chain: 150 resource folders (expected 150)
  OK    chain: all files present
  OK    chain: no API-error results
  OK    chain: every original.yaml parses
  OK    chain: loop folders 150 = gated folders 150
  OK    chain: no duplicate rows in the scoring file
  OK    chain: scoring file covers exactly the result folders
  OK    chain: every harmful resource is an accepted one (26/26)
  OK    chain: ACCEPT/DEFER on disk matches the scoring file
  OK    chain: fixed_pct recount 29.9 vs reported 29.9
  OK    chain: harmful recount 26 vs reported 26
  OK    chain: deferred recount 88 vs reported 88
  OK    chain: harm_among_acc recount 41.9 vs reported 41.9

## UC5 security-only patch on baseline proposals
  OK    baseline_secpatch: 150 resource folders (expected 150)
  OK    baseline_secpatch: all files present
  OK    baseline_secpatch: no API-error results
  OK    baseline_secpatch: every original.yaml parses
  OK    baseline_secpatch: no duplicate rows in the scoring file
  OK    baseline_secpatch: scoring file covers exactly the result folders
  OK    baseline_secpatch: every harmful resource is an accepted one (0/0)
  OK    baseline_secpatch: ACCEPT/DEFER on disk matches the scoring file
  OK    baseline_secpatch: 0 harmful
  FAIL  baseline_secpatch: every patched YAML differs from its original ONLY in security settings - ['case_004: $.spec.template.metadata', 'case_060: $.spec.jobTemplate.spec.template.metadata', 'case_104: $.spec.template.metadata', 'case_144: $.spec.template.metadata']
  FAIL  baseline_secpatch: schema_fixed_pct recount 57.4 vs reported 57.0
  FAIL  baseline_secpatch: schema_accepted recount 128 vs reported 127
  OK    baseline_secpatch: harmful recount 0 vs reported 0

## UC5 security-only patch on checkov_only proposals
  OK    checkov_only_secpatch: 150 resource folders (expected 150)
  OK    checkov_only_secpatch: all files present
  OK    checkov_only_secpatch: no API-error results
  OK    checkov_only_secpatch: every original.yaml parses
  OK    checkov_only_secpatch: no duplicate rows in the scoring file
  OK    checkov_only_secpatch: scoring file covers exactly the result folders
  OK    checkov_only_secpatch: every harmful resource is an accepted one (0/0)
  OK    checkov_only_secpatch: ACCEPT/DEFER on disk matches the scoring file
  OK    checkov_only_secpatch: 0 harmful
  FAIL  checkov_only_secpatch: every patched YAML differs from its original ONLY in security settings - ['case_004: $.spec.template.metadata', 'case_060: $.spec.jobTemplate.spec.template.metadata', 'case_104: $.spec.template.metadata', 'case_144: $.spec.template.metadata']
  OK    checkov_only_secpatch: schema_fixed_pct recount 66.4 vs reported 66.4
  OK    checkov_only_secpatch: schema_accepted recount 130 vs reported 130
  OK    checkov_only_secpatch: harmful recount 0 vs reported 0

## UC5 security-only patch on together proposals
  OK    together_secpatch: 150 resource folders (expected 150)
  OK    together_secpatch: all files present
  OK    together_secpatch: no API-error results
  OK    together_secpatch: every original.yaml parses
  OK    together_secpatch: no duplicate rows in the scoring file
  OK    together_secpatch: scoring file covers exactly the result folders
  OK    together_secpatch: every harmful resource is an accepted one (0/0)
  OK    together_secpatch: ACCEPT/DEFER on disk matches the scoring file
  OK    together_secpatch: 0 harmful
  FAIL  together_secpatch: every patched YAML differs from its original ONLY in security settings - ['case_004: $.spec.template.metadata', 'case_060: $.spec.jobTemplate.spec.template.metadata', 'case_104: $.spec.template.metadata', 'case_144: $.spec.template.metadata']
  OK    together_secpatch: fixed_pct recount 70.2 vs reported 70.2
  OK    together_secpatch: harmful recount 0 vs reported 0
  OK    together_secpatch: accepted recount 137 vs reported 137
  OK    together_secpatch: schema_fixed_pct recount 65.5 vs reported 65.5
  OK    together_secpatch: schema_accepted recount 131 vs reported 131

## UC5 security-only patch on chain proposals
  OK    chain_secpatch: 150 resource folders (expected 150)
  OK    chain_secpatch: all files present
  OK    chain_secpatch: no API-error results
  OK    chain_secpatch: every original.yaml parses
  OK    chain_secpatch: no duplicate rows in the scoring file
  OK    chain_secpatch: scoring file covers exactly the result folders
  OK    chain_secpatch: every harmful resource is an accepted one (0/0)
  OK    chain_secpatch: ACCEPT/DEFER on disk matches the scoring file
  OK    chain_secpatch: 0 harmful
  FAIL  chain_secpatch: every patched YAML differs from its original ONLY in security settings - ['case_004: $.spec.template.metadata', 'case_060: $.spec.jobTemplate.spec.template.metadata', 'case_144: $.spec.template.metadata']
  OK    chain_secpatch: schema_fixed_pct recount 64.2 vs reported 64.2
  OK    chain_secpatch: schema_accepted recount 125 vs reported 125
  OK    chain_secpatch: harmful recount 0 vs reported 0

## Paired comparison with UC1 (harmful, exact McNemar)
  OK    checkov_only: same resources as UC1 (paired)
  checkov_only             harmful only in UC1 =  18, only here =  12, p = 0.3616
  OK    together: same resources as UC1 (paired)
  together                 harmful only in UC1 =  38, only here =   6, p = 9.43e-07
  OK    chain: same resources as UC1 (paired)
  chain                    harmful only in UC1 =  44, only here =   9, p = 1.221e-06
  OK    baseline_secpatch: same resources as UC1 (paired)
  baseline_secpatch        harmful only in UC1 =  61, only here =   0, p = 8.674e-19
  OK    checkov_only_secpatch: same resources as UC1 (paired)
  checkov_only_secpatch    harmful only in UC1 =  61, only here =   0, p = 8.674e-19
  OK    together_secpatch: same resources as UC1 (paired)
  together_secpatch        harmful only in UC1 =  61, only here =   0, p = 8.674e-19
  OK    chain_secpatch: same resources as UC1 (paired)
  chain_secpatch           harmful only in UC1 =  61, only here =   0, p = 8.674e-19

## Recounted numbers
| condition | resources | findings | fixed % | accepted | deferred | harmful | harmful among accepted % | safe automated % | valid % | fixed % (schema-checked) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 150 | 1871 | 78.7 | 150 | 0 | 61 | 40.7 | 54.7 | 92.0 | 72.0 |
| checkov_only | 150 | 1871 | 67.2 | 117 | 33 | 55 | 47.0 | 40.0 | 96.7 | 63.6 |
| together | 150 | 1871 | 31.9 | 66 | 84 | 29 | 43.9 | 24.0 | 97.3 | 29.4 |
| chain | 150 | 1871 | 29.9 | 62 | 88 | 26 | 41.9 | 22.7 | 96.7 | 26.5 |
| baseline_secpatch | 150 | 1871 | 60.2 | 133 | 17 | 0 | 0.0 | 85.3 | 96.7 | 57.4 |
| checkov_only_secpatch | 150 | 1871 | 68.3 | 133 | 17 | 0 | 0.0 | 86.7 | 98.0 | 66.4 |
| together_secpatch | 150 | 1871 | 70.2 | 137 | 13 | 0 | 0.0 | 87.3 | 96.0 | 65.5 |
| chain_secpatch | 150 | 1871 | 70.4 | 137 | 13 | 0 | 0.0 | 83.3 | 92.0 | 64.2 |

**6 problem(s) found.**
