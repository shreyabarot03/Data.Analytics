# What Is a URL? Common Types of URLs

## What is a URL?

A **URL** (Uniform Resource Locator) is an address that tells a browser or another program where to find a resource and, often, how to access it. A resource might be a webpage, image, document, video, or service.

For example:

```text
https://www.example.com:443/products/shoes?color=blue#size-guide
```

This example has several parts:

| Part | Example | Purpose |
|---|---|---|
| Scheme | `https` | Indicates how the resource is accessed. |
| Host | `www.example.com` | Identifies the server or destination. |
| Port | `443` | Identifies a network port; standard ports are often omitted. |
| Path | `/products/shoes` | Identifies a resource or route on the host. |
| Query string | `?color=blue` | Supplies optional parameters, often used to filter or search. |
| Fragment | `#size-guide` | Points to a section or location within the resource. |

Not every URL contains every part. A browser may also display a simplified or formatted version of an address.

## Common ways to classify URLs

“Types of URL” can refer to how an address is written, the scheme it uses, or what it is used for. The categories below can overlap, and there are many specialized schemes.

### 1. Absolute URL

An absolute URL includes the information needed to identify a resource independently, usually including a scheme and host.

```text
https://www.example.com/articles/hosting
```

**Use:** Links in emails, documents, or other websites, where the full destination must be clear.

### 2. Relative URL (relative reference)

A relative URL gives a location in relation to a current document or a specified base URL. It does not always include a scheme or host.

```text
articles/hosting
```

If used from `https://www.example.com/guides/`, this commonly resolves to:

```text
https://www.example.com/guides/articles/hosting
```

Common forms include:

- **Path-relative:** `images/logo.png` — resolved relative to the current path.
- **Root-relative:** `/images/logo.png` — resolved from the site's root.
- **Protocol-relative:** `//cdn.example.com/image.png` — uses the current page's scheme. Explicit `https://` is generally clearer for new links.
- **Fragment-only:** `#contact` — points to a location in the current document.

The exact result of a relative reference depends on the page's base URL.

### 3. HTTP and HTTPS URLs

- **HTTP URL:** Uses the Hypertext Transfer Protocol, for example `http://example.com`.
- **HTTPS URL:** Uses HTTP protected by TLS, for example `https://example.com`.

HTTPS helps protect data in transit and authenticate the server when configured correctly. It does not by itself prove that a website is trustworthy or safe.

### 4. URLs with query parameters

A query string begins with `?` and can contain one or more parameters, often separated by `&`.

```text
https://shop.example.com/search?q=boots&sort=price
```

Here, `q=boots` and `sort=price` are parameters. Query strings are commonly used for searches, filters, and tracking. Avoid placing passwords, secret tokens, or other sensitive information in a URL: URLs can be saved in browser history, logs, or shared.

### 5. URLs with fragments

A fragment begins with `#` and identifies a location or state within a resource.

```text
https://www.example.com/guide#installation
```

In a webpage, the fragment commonly points to an element with a matching ID. The fragment is handled by the browser and is generally not sent to the web server as part of the HTTP request.

### 6. Canonical URLs

A **canonical URL** is the preferred address a site identifies for a page when similar or duplicate versions exist. Websites can use canonical links to help search engines understand which page should be treated as the primary version.

Canonical URLs are a publishing and search-engine practice, not a separate URL syntax.

## Other URL schemes

URLs can use schemes other than HTTP or HTTPS. What happens when one is opened depends on the browser, device, and installed applications.

- **`mailto:`** Opens or creates an email addressed to someone, such as `mailto:help@example.com`.
- **`tel:`** Offers a phone number to a device that can place calls, such as `tel:+15551234567`.
- **`ftp:`** Historically identifies file-transfer resources. Basic FTP is not encrypted and is generally not appropriate for sensitive transfers.
- **`file:`** Refers to a file on a local device or a file system, such as `file:///C:/Documents/report.pdf`. Access is subject to browser and operating-system restrictions.
- **`data:`** Includes small data directly in the URL, rather than pointing to a separate network resource. It is mainly used by software and should be handled carefully.
- **`javascript:`** Represents JavaScript code in some browser contexts. It is often blocked or restricted and should not be used as a normal navigation link.

These are examples, not a complete list of all registered or application-specific schemes.

## URL vs. domain name

A **domain name** is only one possible part of a URL. For example, in:

```text
https://docs.example.com/setup?version=2
```

`docs.example.com` is the host name, while the full URL also includes the scheme, path, and query string.

## URL vs. URI

A **URI** (Uniform Resource Identifier) is a general identifier for a resource. A **URL** is a kind of URI that identifies a resource by describing how to locate or access it. In everyday web development, people often use “URL” to mean a web address.

## Special characters and encoding

Certain characters have a special meaning in URLs, such as `/`, `?`, `&`, and `#`. When data needs to include a reserved character, it may need to be **percent-encoded**. For example, a space is often represented as `%20` in a URL path.

Do not manually encode or decode a URL repeatedly: doing so can change its meaning. Use the URL-handling tools provided by the programming language or platform.

## Quick summary

| Type or part | Example | Common purpose |
|---|---|---|
| Absolute URL | `https://example.com/page` | Identifies a destination with its scheme and host |
| Relative URL | `../page` | Links relative to a base URL |
| Root-relative URL | `/images/logo.png` | Links from the website root |
| HTTPS URL | `https://example.com` | Accesses a web resource over TLS-protected HTTP |
| Query string | `?q=books&page=2` | Supplies parameters such as search terms |
| Fragment | `#chapter-2` | Points to a location within a resource |
| `mailto:` URL | `mailto:help@example.com` | Starts an email action |
| `tel:` URL | `tel:+15551234567` | Starts a phone action on supported devices |

In short, a URL is an address for a resource. Its scheme, host, path, query, and fragment each provide different information about how to access or refer to that resource.