# Manual Validation Template

Finding: `e5d4460b6790`
Location: `application/admin/controller/Make.php:1487`
Category: `Authentication Bypass`

Code context:

```text
1484:         $this->_param['start'] = ++$start;
1485:         $this->echoLink(lang('server_rest'));
1486:         $url = url('make/make') .'?'. http_build_query($this->_param);
1487:         if(ENTRANCE=='admin'){
1488:             mac_jump($url, 3);
1489:         }
1490:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.