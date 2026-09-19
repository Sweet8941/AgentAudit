# Manual Validation Template

Finding: `3aa84212ce6d`
Location: `extend/phpmailer/src/PHPMailer.php:1536`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
1533: 
1534:         if ($this->SingleTo) {
1535:             foreach ($this->SingleToArray as $toAddr) {
1536:                 $mail = @popen($sendmail, 'w');
1537:                 if (!$mail) {
1538:                     throw new Exception($this->lang('execute') . $this->Sendmail, self::STOP_CRITICAL);
1539:                 }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.