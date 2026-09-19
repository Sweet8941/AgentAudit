# Manual Validation Template

Finding: `a7950527cedd`
Location: `application/common/util/Ftp.php:107`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
104: 		return true; 
105: 	} 
106: 	function nlist($dir){ 
107: 		return @ftp_nlist($this->_conn, $dir); 
108: 	}
109: 	function bye() {
110:    		return ftp_close($this->_conn);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.