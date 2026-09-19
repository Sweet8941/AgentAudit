# Manual Validation Template

Finding: `49cf273283b8`
Location: `application/common/util/Ftp.php:56`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
53: 			$mode = FTP_ASCII;
54: 		}
55: 		$this->mkdirs(dirname($remote_file)); 
56: 		$rs = @ftp_put($this->_conn, $remote_file, $local_file, $mode); 
57: 		return $rs; 
58: 	}
59: 	function mkdirs($dir){
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.