# Manual Validation Template

Finding: `f88e6e27eccc`
Location: `static/ueditor/dialogs/scrawl/scrawl.js:629`
Category: `Unsafe Evaluation`

Code context:

```text
626:     maskLayer.innerHTML = html;
627: }
628: //执行确认按钮方法
629: function exec(scrawlObj) {
630:     if (scrawlObj.isScrawl) {
631:         addMaskLayer(lang.scrawlUpLoading);
632:         var base64 = scrawlObj.getCanvasData();
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.