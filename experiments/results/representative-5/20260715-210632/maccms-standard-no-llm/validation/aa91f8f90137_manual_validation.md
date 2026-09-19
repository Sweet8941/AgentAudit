# Manual Validation Template

Finding: `aa91f8f90137`
Location: `application/common/util/Ftp.php:47`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
44: 		} 
45: 	}
46: 	function pasv($mode=true){ 
47: 		return @ftp_pasv($this->_conn, true);
48: 	}
49: 	function put($local_file, $remote_file, $mode='B'){ 
50: 		if($mode == 'B'){ 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.