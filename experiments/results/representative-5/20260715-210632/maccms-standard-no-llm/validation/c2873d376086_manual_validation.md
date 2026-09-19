# Manual Validation Template

Finding: `c2873d376086`
Location: `application/admin/controller/Make.php:1155`
Category: `Authentication Bypass`

Code context:

```text
1152:         $this->_param['start'] = ++$start;
1153:         $this->echoLink(lang('server_rest'));
1154:         $url = url('make/make') .'?'. http_build_query($this->_param);
1155:         if(ENTRANCE=='admin'){
1156:             mac_jump($url, 3);
1157:         }
1158:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.