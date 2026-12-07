# actions

Shared GitHub Actions for kiki-ki's repositories.

## status-check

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
