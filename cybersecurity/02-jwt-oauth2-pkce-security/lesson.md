# JWT, OAuth2 PKCE & Refresh Token Rotation Security Lab (Tested Python Defense) — Full Instructor Narration & Production Script

- **Lesson ID:** `cybersecurity-02-jwt-oauth2-pkce-security`
- **Academy Category #42:** Identity and access management (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 4-6 (Advanced)
- **Prerequisites:** cybersecurity/01-api-security-owasp

## Long Tutorial Spoken Script

### 00:00 Why Base64 JWT Headers Can Forge Admin Access
A JWT looks encrypted to beginners, yet anyone can decode its header and payload with plain Base64 in two seconds! Even scarier: historical JWT libraries trusted the attacker-supplied alg header directly from the incoming token! Switch alg to none, strip the signature off the end, and vulnerable servers cheerfully let forged admin claims straight through! Today we build a zero-dependency HS256 JWT verifier, implement OAuth2 PKCE S256 verification, and build refresh-token replay detection that revokes stolen families on contact.

### 00:50 Inside the Three Parts of a Signed JWT
Remember the golden rule of JWTs: signed does NOT mean secret! A JWS consists of three Base64Url segments separated by dots: Header, Payload Claims, and Cryptographic Signature computed over the exact ASCII header-dot-payload bytes. Without signature verification using your server's pinned algorithm and secret, claims like sub, aud, and exp are nothing more than unverified JSON written by whoever sent the HTTP request.

### 01:45 Fixing the alg=none and Timing-Attack Traps
Notice two classic implementation failures in homegrown JWT verifiers. First, using decode without enforcing an expected algorithm lets an attacker rewrite alg to none and omit the signature completely. Second, comparing signatures with double-equals leaks byte timing side channels. Inside verify_jwt lines forty-one through forty-eight of jwt_pkce_lab.py, we reject any header whose alg is not HS256 first, then verify the HMAC SHA-256 digest strictly via hmac.compare_digest.

### 02:35 Walkthrough of verify_jwt Claims Validation
Checking the signature alone still isn't enough! Look at lines fifty through fifty-six of jwt_pkce_lab.py: verify_jwt checks exp strictly against current time so leaked tokens expire automatically, and verifies both aud audience and iss issuer! Why check aud? Because if one microservice lets users upload profile tokens signed by the same identity provider, enforcing audience prevents a token meant for auth-profile from being replayed against your billing service!

### 03:30 How OAuth2 PKCE Stops Authorization Code Interception
Move over to mobile apps and browser SPAs: public clients CANNOT hold a client secret safely! Without PKCE, any malicious app intercepting your OAuth redirect URI steals the one-time authorization code and exchanges it for tokens directly. With PKCE S256, your app creates a random verifier, hashes it with SHA-256 into a challenge before login, sends only the challenge initially, and proves possession of the original secret verifier during token exchange!

### 04:20 Inspecting generate_pkce_pair and verify_pkce
Inspect lines fifty-nine through sixty-seven in jwt_pkce_lab.py. Notice generate_pkce_pair builds a cryptographically random thirty-two-byte verifier via Python's secrets module, hashes its ASCII bytes with SHA-256, and Base64Url-encodes the digest without trailing equals padding. On the authorization server side, verify_pkce recomputes SHA-256 over the submitted verifier and compares against the saved challenge using hmac.compare_digest—never use weak plain PKCE when S256 is supported!

### 05:10 Refresh Token Rotation & Instant Replay Detection
Now ask what happens if a refresh token still gets stolen off a compromised laptop. Long-lived static refresh tokens let attackers mint new access tokens quietly for months! Look at RefreshTokenFamilyStore lines seventy through ninety: every refresh issues a brand-new token and marks the previous token inside used. If EITHER the attacker OR legitimate client replays an already-rotated token from used, line eighty-three sets revoked equals True—killing both attacker and victim access instantly!

### 06:05 Where to Store Tokens & Session Tradeoffs
Engineers constantly debate cookies versus localStorage versus OAuth JWTs. Keep refresh tokens OUT of JavaScript-readable localStorage whenever running a web app with a backend—store sessions inside HttpOnly, Secure, SameSite cookies instead so XSS scripts cannot exfiltrate them! Use short-lived five-to-fifteen-minute JWTs only when stateless horizontal verification across microservices matters, and use stateful server sessions when instant per-request logout revocation beats stateless scaling.

### 07:05 Verifying Forgeries and Replays With Security Tests
Look at test_jwt_pkce_lab.py: our automated tests forge a real alg=none unsigned JWT, test exact timestamp expiration at second 1061, tamper one character onto a PKCE verifier, and verify that rotating t1 to t2 followed by replaying t1 immediately blocks even legitimate t2! Both defensive security unit tests run and pass locally in one millisecond.

### 07:45 Asymmetric RS256/EdDSA & JWKS Key Rotation Across Microservices
Wait—what if you run twenty downstream microservices instead of one single auth monolith? With symmetric HS256, EVERY downstream service needs the exact same shared signing secret—meaning compromising ANY low-risk notification microservice lets an attacker mint valid admin tokens for billing! Production identity providers solve this cleanly with asymmetric RS256 or EdDSA: only the central Auth Server holds the private signing key, while microservices fetch public JWKS certificates by kid header and rotate old key IDs cleanly with zero downtime.

### 08:25 Securing Cookie Sessions Against CSRF With SameSite & Origin Checks
Remember earlier we recommended HttpOnly, Secure cookies over localStorage to stop XSS theft? Here is the crucial partner safeguard: cookies attach automatically on cross-site requests unless configured safely! Set SameSite equals Lax or Strict on session cookies, require an explicit anti-CSRF header or double-submit token on every POST/PUT/DELETE mutation, and inspect Origin and Sec-Fetch-Site headers on state-changing routes so rogue websites cannot trigger silent authenticated transfers behind your user's back.

### 09:05 Practical Security Lab & Debugging Clock Skew
Notice one operational hiccup teams hit on cloud clusters: server clocks drifting by ten or thirty seconds between your auth box and API pods! Standard JWT libraries accept a tiny configurable leeway parameter—say fifteen seconds—exclusively around exp and nbf timestamps while still rejecting stale minutes-old tokens! Try extending verify_jwt inside jwt_pkce_lab.py to enforce nbf not-before claims plus a bounded ten-second clock leeway, and write a unit test proving eleven-second expired tokens still fail cleanly!

### 07:55 Security Checklist & Interview Takeaways
Keep four non-negotiables in your auth checklist: always pin allowed JWT algorithms server-side and check exp, aud, and iss; compare signatures in constant time; enforce PKCE S256 on every mobile and SPA OAuth2 flow; and combine short access lifetimes with single-use rotating refresh token families. Check out the full verified Python lab in our GitHub tutorials repo!

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: The Famous JWT alg=none Forgery Bug Explained in 30 Seconds
**Hook:** Why decoding a JWT without pinning algorithms hands attackers admin!
Wait—anyone can change a JWT header to alg equals none and erase the signature! If your server blindly reads the header algorithm from the incoming token, forged admin claims walk straight past authentication! Always pin allowed algorithms strictly on the server before checking signatures!

### Short 2: JWT Is NOT Encrypted! Stop Putting Secrets Inside Payload!
**Hook:** Anyone can read your JWT payload with plain Base64!
Beginners think JWT tokens hide user secrets like encryption—WRONG! Default JWTs are only Base64Url signed, NOT encrypted! Never pack passwords, internal API keys, or PII into JWT claims—anyone holding the token can decode every claim in two lines of JavaScript!

### Short 3: How OAuth2 PKCE Stops Stolen Login Redirect Codes!
**Hook:** Why mobile & SPA OAuth apps MUST enable PKCE S256!
Mobile and React apps can't keep OAuth client secrets secret—anyone decompiling the bundle sees them! PKCE solves this cleanly: your app sends a SHA-256 challenge hash up front, then proves it holds the original random secret verifier when swapping the auth code for tokens!

### Short 4: How Refresh Token Rotation Catches Hackers Instantly!
**Hook:** One trick catches stolen refresh tokens the second they're replayed!
Stolen long-lived refresh tokens stay silent for months unless you rotate! With refresh token rotation, every refresh mints a fresh token and invalidates the old one. If an already-used token EVER returns twice, revoke the ENTIRE token family immediately—locking out the attacker on contact!

### Short 5: NEVER Store Auth Tokens in localStorage! Here Is Why
**Hook:** One malicious npm script reads ALL of localStorage!
Stop stashing OAuth refresh tokens inside browser localStorage! A single third-party analytics script or XSS vulnerability can dump window.localStorage in one line of code! Store web session cookies as HttpOnly, Secure, and SameSite instead so JavaScript cannot even touch them!

### Short 6: Why Every JWT Verifier Must Check aud (Audience)!
**Hook:** Validating JWT signatures alone allows Cross-Service Replay!
Checking signature and exp isn't enough when one identity provider signs tokens for multiple APIs! If you skip checking the aud claim, an attacker can take a token issued for your low-risk analytics API and replay it straight against billing! Enforce exact aud and iss every time!

### Short 7: Never Use == to Compare HMAC Signatures or Tokens!
**Hook:** Plain string == leaks secret digest bytes via timing!
Subtle Python security trap: using double-equals to compare API keys, webhook signatures, or HMAC digests stops the microsecond the first mismatched byte fails! Use hmac.compare_digest instead so comparison always takes constant time regardless of where bytes differ!

### Short 8: JWT vs Stateful Sessions: Which Wins in Production?
**Hook:** Why microservices love JWTs—until someone clicks Log Out All!
Can't decide between stateless JWTs and Redis sessions? JWTs eliminate DB lookups per request across microservices, but you CANNOT immediately revoke a valid 24-hour JWT! Keep JWT lifetime tiny—5 to 15 minutes—or pair with Redis revocation when instant logout matters!
