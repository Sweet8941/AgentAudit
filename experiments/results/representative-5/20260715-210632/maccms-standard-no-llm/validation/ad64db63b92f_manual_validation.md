# Manual Validation Template

Finding: `ad64db63b92f`
Location: `application/common/model/User.php:819`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
816:         }
817:         $info = $info->toArray();
818:         $login_check = md5($info['user_random'] . '-' . $info['user_name']. '-' . $info['user_id'] .'-' );
819:         if($login_check != $user_check) {
820:             return ['code' => 1003, 'msg' => lang('model/user/not_login')];
821:         }
822: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.