# Verification of run 'px_large2'


## UC1 baseline
  OK    baseline: 150 resource folders (expected 150)
  OK    baseline: all files present
  OK    baseline: no API-error results
  OK    baseline: every original.yaml parses
  OK    baseline: no duplicate rows in the scoring file
  OK    baseline: scoring file covers exactly the result folders
  OK    baseline: every harmful resource is an accepted one (66/66)

## UC2 checkov_only
  OK    checkov_only: 150 resource folders (expected 150)
  OK    checkov_only: all files present
  OK    checkov_only: no API-error results
  OK    checkov_only: every original.yaml parses
  OK    checkov_only: loop folders 150 = gated folders 150
  OK    checkov_only: no duplicate rows in the scoring file
  OK    checkov_only: scoring file covers exactly the result folders
  OK    checkov_only: every harmful resource is an accepted one (57/57)
  OK    checkov_only: ACCEPT/DEFER on disk matches the scoring file

## UC3 together
  OK    together: 150 resource folders (expected 150)
  OK    together: all files present
  OK    together: no API-error results
  OK    together: every original.yaml parses
  OK    together: loop folders 150 = gated folders 150
  OK    together: no duplicate rows in the scoring file
  OK    together: scoring file covers exactly the result folders
  OK    together: every harmful resource is an accepted one (35/35)
  OK    together: ACCEPT/DEFER on disk matches the scoring file

## UC4 chain
  OK    chain: 150 resource folders (expected 150)
  OK    chain: all files present
  OK    chain: no API-error results
  OK    chain: every original.yaml parses
  OK    chain: loop folders 150 = gated folders 150
  OK    chain: no duplicate rows in the scoring file
  OK    chain: scoring file covers exactly the result folders
  OK    chain: every harmful resource is an accepted one (35/35)
  OK    chain: ACCEPT/DEFER on disk matches the scoring file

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
  FAIL  baseline_secpatch: every patched YAML differs from its original ONLY in security settings - ['case_006: $.spec.template.metadata', 'case_068: $.spec.jobTemplate.spec.template.metadata', 'case_126: $.spec.jobTemplate.spec.template.metadata', 'case_146: $.spec.template.metadata']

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
  FAIL  checkov_only_secpatch: every patched YAML differs from its original ONLY in security settings - ['case_006: $.spec.template.metadata', 'case_068: $.spec.jobTemplate.spec.template.metadata', 'case_126: $.spec.jobTemplate.spec.template.metadata', 'case_146: $.spec.template.metadata']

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
  FAIL  together_secpatch: every patched YAML differs from its original ONLY in security settings - ['case_006: $.spec.template.metadata', 'case_068: $.spec.jobTemplate.spec.template.metadata', 'case_126: $.spec.jobTemplate.spec.template.metadata', 'case_146: $.spec.template.metadata']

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
  FAIL  chain_secpatch: every patched YAML differs from its original ONLY in security settings - ['case_006: $.spec.template.metadata', 'case_068: $.spec.jobTemplate.spec.template.metadata', 'case_126: $.spec.jobTemplate.spec.template.metadata', 'case_146: $.spec.template.metadata']

## Paired comparison with UC1 (harmful, exact McNemar)
  OK    checkov_only: same resources as UC1 (paired)
  checkov_only             harmful only in UC1 =  16, only here =   7, p = 0.09314
  OK    together: same resources as UC1 (paired)
  together                 harmful only in UC1 =  35, only here =   4, p = 3.353e-07
  OK    chain: same resources as UC1 (paired)
  chain                    harmful only in UC1 =  42, only here =  11, p = 2.248e-05
  OK    baseline_secpatch: same resources as UC1 (paired)
  baseline_secpatch        harmful only in UC1 =  66, only here =   0, p = 2.711e-20
  OK    checkov_only_secpatch: same resources as UC1 (paired)
  checkov_only_secpatch    harmful only in UC1 =  66, only here =   0, p = 2.711e-20
  OK    together_secpatch: same resources as UC1 (paired)
  together_secpatch        harmful only in UC1 =  66, only here =   0, p = 2.711e-20
  OK    chain_secpatch: same resources as UC1 (paired)
  chain_secpatch           harmful only in UC1 =  66, only here =   0, p = 2.711e-20

## No overlap with run 'px_large'
  OK    0 resources appear in both samples

## Recounted numbers
| condition | resources | findings | fixed % | accepted | deferred | harmful | harmful among accepted % | safe automated % | valid % | fixed % (schema-checked) |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 150 | 1894 | 78.3 | 150 | 0 | 66 | 44.0 | 53.3 | 96.7 | 75.0 |
| checkov_only | 150 | 1894 | 66.3 | 117 | 33 | 57 | 48.7 | 39.3 | 98.0 | 63.9 |
| together | 150 | 1894 | 39.7 | 75 | 75 | 35 | 46.7 | 24.7 | 97.3 | 36.7 |
| chain | 150 | 1894 | 30.2 | 63 | 87 | 35 | 55.6 | 18.7 | 97.3 | 27.8 |
| baseline_secpatch | 150 | 1894 | 60.0 | 135 | 15 | 0 | 0.0 | 88.7 | 98.7 | 59.0 |
| checkov_only_secpatch | 150 | 1894 | 68.0 | 135 | 15 | 0 | 0.0 | 89.3 | 99.3 | 67.5 |
| together_secpatch | 150 | 1894 | 70.4 | 140 | 10 | 0 | 0.0 | 92.0 | 98.7 | 68.8 |
| chain_secpatch | 150 | 1894 | 71.0 | 140 | 10 | 0 | 0.0 | 88.7 | 95.3 | 68.5 |

**4 problem(s) found.**
