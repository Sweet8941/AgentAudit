# Manual Validation Template

Finding: `ecd16aed917c`
Location: `application/common/util/Ftp.php:25`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
22: 		if(!$this->_conn){
23: 			return -1;//FTP服务器连接失败! 请检查服务器地址和端口
24: 		}
25: 		$this->_rs = @ftp_login($this->_conn, $this->_config['ftp_user'], $this->_config['ftp_pwd']); 
26: 		if(!$this->_rs){ 
27: 			return -2; //FTP登录错误! 请检查用户名和密码
28: 		} 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.