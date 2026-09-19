# Manual Validation Template

Finding: `636a63fe0ea3`
Location: `application/common/util/Ftp.php:110`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
107: 		return @ftp_nlist($this->_conn, $dir); 
108: 	}
109: 	function bye() {
110:    		return ftp_close($this->_conn);
111: 	}	
112: } 
113: ?>
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.