# Examples

The current working five-panel example is defined in
[`config/example-cover.yml`](../config/example-cover.yml). It uses the sample
photographs in `assets/source/` and the shared background
`assets/background/bkg.jpg`.

To create another cover, copy the YAML file, change the input paths and
composition settings, and run the builder with the new configuration:

```bash
python scripts/build-cover.py --config config/my-cover.yml
```

See the [YAML configuration reference](../docs/configuration.md) for the
meaning of each setting and the supported background modes.

The repository currently provides a working project-specific example, not a
pack of generic stock assets. Check image rights before redistributing the
photographs or using them in another publication. Additional neutral,
redistributable example assets can be added separately once their licensing
is established.
