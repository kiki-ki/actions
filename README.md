# actions

Shared GitHub Actions for kiki-ki's repositories.

## status-check

Fails unless every job in `needs` succeeded, and logs each job's result. A skipped or cancelled job fails it, so the required check never passes without the jobs it guards.

```yaml
status-check:
  runs-on: ubuntu-latest
  if: always()
  needs: [build, test]
  steps:
    - uses: kiki-ki/actions/status-check@<commit SHA>
      with:
        needs: ${{ toJSON(needs) }}
```
