# Manual Validation Template

Finding: `1f880d47de80`
Location: `application/common/util/Ftp.php:81`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
78: 		return @ftp_mkdir($this->_conn, $dir); 
79: 	} 
80: 	function unlink($file){ 
81: 		return @ftp_delete($this->_conn, $file); 
82: 	}
83: 	function rename($old_name, $new_name){ 
84: 		return @ftp_rename($this->_conn, $old_name, $new_name); 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.