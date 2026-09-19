# Manual Validation Template

Finding: `d24087a2b4a1`
Location: `application/admin/controller/Make.php:384`
Category: `Authentication Bypass`

Code context:

```text
381:             $url = url('make/make') .'?'. http_build_query($this->_param);
382: 
383:             $this->echoLink('【'.$type_info['type_name'].'】'.lang('admin/make/list_make_complate_later'));
384:             if(ENTRANCE=='admin') {
385:                 mac_jump($url, 3);
386:             }
387:             exit;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.