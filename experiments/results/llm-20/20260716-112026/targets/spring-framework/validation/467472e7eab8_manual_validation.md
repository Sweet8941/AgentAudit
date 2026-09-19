# Manual Validation Template

Finding: `467472e7eab8`
Location: `spring-core/src/main/java/org/springframework/util/SerializationUtils.java:66`
Category: `Insecure Deserialization`

Code context:

```text
63: 		if (bytes == null) {
64: 			return null;
65: 		}
66: 		try (ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(bytes))) {
67: 			return ois.readObject();
68: 		}
69: 		catch (IOException ex) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.