# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability, please email the maintainers privately rather than using the issue tracker.

**Please do not disclose security vulnerabilities publicly until they have been handled.**

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Security Considerations

### API Credentials

**NEVER** commit your `client_secrets.json` file to version control. This file contains sensitive OAuth2 credentials.

- The `.gitignore` file is configured to exclude this file
- Always obtain your own credentials from [Google Cloud Console](https://console.cloud.google.com/)
- Store credentials securely

### Token Storage

- OAuth tokens are stored in `~/.yt-cli/token.json`
- This directory should have appropriate file permissions (user-only access)
- Tokens are encrypted by Google's OAuth libraries

### Third-Party Dependencies

We regularly update dependencies to patch security vulnerabilities. Please:

- Keep your installation up to date: `pip install --upgrade youtube-cli`
- Report any vulnerable dependencies you discover

## Best Practices for Users

1. **Keep mpv updated**: `brew upgrade mpv`
2. **Update dependencies regularly**: `pip install --upgrade youtube-cli`
3. **Use virtual environments** to isolate dependencies
4. **Review OAuth permissions** before granting access
5. **Don't share your credentials** or tokens

## Acknowledgments

We appreciate security researchers who report vulnerabilities responsibly.
