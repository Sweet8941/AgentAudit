# Manual Validation Template

Finding: `148e0b3d344e`
Location: `application/common/util/Ftp.php:39`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
36: 		return @ftp_chdir($this->_conn,$dir);
37: 	}
38: 	function is_file($file){
39: 		$buff = @ftp_mdtm($this->_conn, $file); 
40: 		if($buff != -1){ 
41: 			return true; 
42: 		}else{
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.