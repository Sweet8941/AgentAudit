# Manual Validation Template

Finding: `e94a42fc100f`
Location: `application/common/util/Ftp.php:21`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
18:  		$this->_config = array_merge($this->_config, $config); 
19: 	} 
20: 	function connect(){ 
21: 		$this->_conn = @ftp_connect($this->_config['ftp_host'],$this->_config['ftp_port'],$this->_config['ftp_timeout']); 
22: 		if(!$this->_conn){
23: 			return -1;//FTP服务器连接失败! 请检查服务器地址和端口
24: 		}
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.