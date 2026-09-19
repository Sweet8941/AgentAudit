# Manual Validation Template

Finding: `9d43bdb7ac0b`
Location: `application/common/util/Ftp.php:78`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
75: 		return true; 
76: 	} 
77: 	function mkdir($dir){ 
78: 		return @ftp_mkdir($this->_conn, $dir); 
79: 	} 
80: 	function unlink($file){ 
81: 		return @ftp_delete($this->_conn, $file); 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.