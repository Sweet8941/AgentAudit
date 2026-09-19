# Manual Validation Template

Finding: `d919b9a16c26`
Location: `application/common/util/Ftp.php:87`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
84: 		return @ftp_rename($this->_conn, $old_name, $new_name); 
85: 	}
86: 	function rmdir($dir){ 
87: 		return @ftp_rmdir($this->_conn, $dir);
88: 	}
89: 	function rmdirs($dir, $flag=1){
90: 		$res = $this->rmdir($dir) || $this->unlink($dir); 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.