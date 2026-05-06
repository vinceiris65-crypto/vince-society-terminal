# Vince Society Plugins

Plugins are future extension modules that can add commands without modifying the core engine.

Planned examples:

- Network tools plugin
- Git integration plugin
- System monitor plugin

Recommended shape:

```text
plugins/example_plugin/
├── plugin.json
└── main.py
```

The core does not auto-load arbitrary plugin code yet. That boundary is intentional for v1.x safety.
