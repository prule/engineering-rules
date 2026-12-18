## Tools

- **build**: Gradle Kotlin DSL with the wrapper committed and every version in `gradle/libs.versions.toml`. `./run <task>` calls `./gradlew <task>`.
- **format**: Spotless with ktfmt for Kotlin and google-java-format for Java.
- **markdown**: Spotless `flexmark()` on `*.md`.
- **lint**: detekt for Kotlin; Error Prone for Java.
- **null-safety**: Kotlin's own types. Java: JSpecify `@NullMarked` in every `package-info.java`, checked by NullAway at error level.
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

- Contract first: generate the server interfaces from `openapi.yaml` (`interfaceOnly: true`). CI lints it with Spectral and diffs it with oasdiff.
- Every error is RFC 9457 Problem Details with a stable `type`, mapped from domain errors in a `@RestControllerAdvice`. Never let a persistence or framework exception, a stack trace or SQL reach the client.
- Version in the path (`/api/v1`). A breaking change is a new version.
- Never return an unbounded collection: paginate with `page`, capped `size` and `sort` (`sort=-createdAt` for descending). Return total items and pages, with `next` and `prev` in `_links`.
- POSTs that must not repeat take an `Idempotency-Key`, generated once per user intent and reused on retries. Replay the stored response; return `409` while the first is in flight.
- `_links` (Spring HATEOAS `linkTo`) list only the actions the resource's state and the caller's permissions allow. A feature flag adds or omits a link.
- Validate request DTOs with `jakarta.validation`; never expose domain entities as JSON.
