# Manual Validation Template

Finding: `d87ab830fba3`
Location: `src/flask/app.py:804`
Category: `Dangerous Configuration`

Code context:

```text
801:            Flask will suppress any server error with a generic error page
802:            unless it is in debug mode.  As such to enable just the
803:            interactive debugger without the code reloading, you have to
804:            invoke :meth:`run` with ``debug=True`` and ``use_reloader=False``.
805:            Setting ``use_debugger`` to ``True`` without being in debug mode
806:            won't catch any exceptions because there won't be any to
807:            catch.
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.