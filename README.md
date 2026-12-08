# Developer Roadmaps

Five self-study roadmaps in Vietnamese: System Design, Backend, DevOps, Security and Embedded. Each topic has diagrams, a worked problem, a hands-on lab (except System Design) and a self-check quiz. Topics link across roadmaps.

Open `index.html` in a browser. Each roadmap is at `<slug>/index.html`. Progress is stored in the browser's localStorage.

## Layout

- `src/roadmaps.py`: floors, icons and page copy for every roadmap
- `src/<slug>/brief.md`: topic list, writer assignment and outline
- `src/<slug>/parts/<id>.html`: one file per topic
- `src/<slug>/howto.html`, `src/<slug>/end.html`: intro rules and closing section
- `src/shell.html`, `src/hub.html`: page templates
- `CONVENTIONS.md`: writing and diagram rules for topic files

## Editing

- Check: `python3 src/check.py src/<slug>/parts/*.html`
- Build: `python3 src/build.py` (all roadmaps and the hub) or `python3 src/build.py backend`
