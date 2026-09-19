# Manual Validation Template

Finding: `f9a15bcf619b`
Location: `src/wp-admin/includes/upgrade.php:2386`
Category: `Insecure Deserialization`

Code context:

```text
2383: 		while ( $rows = $wpdb->get_results( "SELECT meta_key, meta_value FROM {$wpdb->sitemeta} ORDER BY meta_id LIMIT $start, 20" ) ) {
2384: 			foreach ( $rows as $row ) {
2385: 				$value = $row->meta_value;
2386: 				if ( ! @unserialize( $value ) ) {
2387: 					$value = stripslashes( $value );
2388: 				}
2389: 				if ( $value !== $row->meta_value ) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.