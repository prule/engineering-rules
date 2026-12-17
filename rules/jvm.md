## Tools

- **build**: Gradle Kotlin DSL with the wrapper committed and every version in `gradle/libs.versions.toml`. `./run <task>` calls `./gradlew <task>`; build logic stays in Gradle.
- **format**: Spotless with ktfmt for Kotlin and google-java-format for Java.
- **markdown**: Spotless `flexmark()` on `*.md`.
- **lint**: detekt for Kotlin; Error Prone for Java.
- **null-safety**: Kotlin's own types. Java: JSpecify `@NullMarked` in every `package-info.java`, checked by NullAway in Error Prone at error level.
- **coverage**: JaCoCo XML from `./gradlew check`.

## JVM service

- Kotlin + Spring Boot + jOOQ by default; Java when the project says so.
- jOOQ classes are generated from the Flyway migrations and never leave the repository adapter.
- ArchUnit tests enforce that the domain imports no Spring, Jakarta or Jackson.
- Prefer test slices (`@WebMvcTest`, `@JooqTest`); one `@SpringBootTest` smoke test. Integration tests use Testcontainers with real Postgres, never H2.
- `@Transactional` at the use-case boundary, never on a repository. One repository per aggregate root, returning domain objects.
- Configuration via `@ConfigurationProperties`. Structured JSON logs with a correlation ID; never log personal data.
- Expose the deployed version at `/actuator/info`. Flyway migrations are forward-only; never edit an applied one.

## REST API

- Contract first: write `openapi.yaml`, generate the server interfaces (`interfaceOnly: true`), implement them. Lint it with Spectral and check breaking changes with oasdiff in CI.
- Every error is RFC 9457 Problem Details with a stable `type`.
- Version in the path (`/api/v1`). Adding a field or endpoint is not breaking; a breaking change is a new version.
- Never return an unbounded collection: paginate with `page`, `size` (capped) and `sort`, and return totals.
- Unsafe POSTs that must not repeat (payments, orders) take an `Idempotency-Key` header and replay the stored response.
- Validate request DTOs with `jakarta.validation`; never expose domain entities as JSON.
