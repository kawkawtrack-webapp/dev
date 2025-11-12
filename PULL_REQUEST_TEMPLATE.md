# Pull Request Template

## Description

Please provide a clear and concise description of your changes:

- What problem does this PR solve?
- What is the solution?
- How does this impact users?
- Are there any breaking changes?

## Type of Change

Please check all that apply:

- [ ] **Bug fix** (non-breaking change that fixes an issue)
- [ ] **New feature** (non-breaking change that adds functionality)
- [ ] **Breaking change** (fix or feature that would cause existing functionality to not work as expected)
- [ ] **Documentation update** (changes to documentation only)
- [ ] **Performance improvement** (code changes that improve performance)
- [ ] **Code refactoring** (code changes that neither fix a bug nor add a feature)
- [ ] **Test improvement** (addition or improvement to tests)
- [ ] **Other** (please describe)

## Testing

### Manual Testing

Please describe how you tested your changes:

- [ ] Tested on desktop (Chrome, Firefox, Safari)
- [ ] Tested on mobile (iOS Safari, Android Chrome)
- [ ] Tested with different image sizes and formats
- [ ] Tested error scenarios (network failures, timeouts, etc.)

### Automated Testing

Please check all that apply:

- [ ] All existing tests pass
- [ ] New tests added for new functionality
- [ ] Test coverage maintained or improved
- [ ] Performance tests pass (if applicable)

## Screenshots/Videos

If your changes affect the UI, please include screenshots or videos:

### Before
<!-- Add screenshots/videos of the current behavior -->

### After
<!-- Add screenshots/videos of the new behavior -->

## Checklist

### Code Quality

- [ ] Code follows project's coding standards
- [ ] Code is properly formatted (Black/isort for Python, Prettier for JavaScript)
- [ ] Self-review of code completed
- [ ] Code is commented where necessary
- [ ] No console errors or warnings

### Documentation

- [ ] API documentation updated (if applicable)
- [ ] README updated (if applicable)
- [ ] Technical documentation updated (if applicable)
- [ ] User-facing documentation updated (if applicable)

### Testing

- [ ] All tests pass locally
- [ ] Integration tests pass
- [ ] API tests pass
- [ ] Performance tests pass (if applicable)
- [ ] Manual testing completed

### Security

- [ ] No sensitive data exposed
- [ ] Input validation implemented
- [ ] Authentication/authorization considered
- [ ] Dependencies checked for vulnerabilities

### Performance

- [ ] No performance regressions
- [ ] Memory usage considered
- [ ] Database queries optimized (if applicable)
- [ ] API response times acceptable

### Deployment

- [ ] Environment variables documented
- [ ] Database migrations included (if applicable)
- [ ] Deployment steps documented
- [ ] Rollback plan considered

## Additional Context

### Related Issues

Please link any related issues:

- Closes #<issue_number>
- Related to #<issue_number>
- Depends on #<issue_number>

### Dependencies

Please list any dependencies this PR has:

- [ ] Frontend dependencies updated
- [ ] Backend dependencies updated
- [ ] External API changes required
- [ ] Database schema changes required

### Breaking Changes

If this PR includes breaking changes, please describe:

1. **What is breaking?**
2. **Who is affected?**
3. **How to migrate?**
4. **Why is this necessary?**

### Performance Impact

If this PR affects performance, please describe:

1. **What is the impact?**
2. **How was it measured?**
3. **Before/After metrics:**

### Security Considerations

If this PR has security implications, please describe:

1. **What are the security implications?**
2. **How are they mitigated?**
3. **What additional testing was done?**

## Review Focus Areas

Please highlight any specific areas you'd like reviewers to focus on:

- [ ] **Frontend components** (React components, state management)
- [ ] **Backend services** (API endpoints, business logic)
- [ ] **AI/ML integration** (Gemini AI, image processing)
- [ ] **Database operations** (queries, migrations)
- [ ] **Performance** (response times, resource usage)
- [ ] **Security** (authentication, input validation)
- [ ] **Testing** (test coverage, test quality)
- [ ] **Documentation** (API docs, user guides)

## Deployment Instructions

If special deployment instructions are needed, please provide them:

```bash
# Example deployment steps
# 1. Run database migrations
# 2. Clear cache
# 3. Restart services
```

## Rollback Plan

If this PR needs to be rolled back, please provide instructions:

```bash
# Example rollback steps
# 1. Revert database migrations
# 2. Restore previous version
# 3. Restart services
```

## Additional Notes

Any additional information that reviewers should know:

- [ ] This PR requires configuration changes
- [ ] This PR affects external API integrations
- [ ] This PR includes experimental features
- [ ] This PR has dependencies on other PRs

## Reviewer Guidelines

### For Code Reviewers

When reviewing this PR, please consider:

1. **Functionality**: Does the code work as intended?
2. **Performance**: Are there any performance implications?
3. **Security**: Are there any security concerns?
4. **Testing**: Are the tests adequate?
5. **Documentation**: Is the documentation clear and complete?
6. **Breaking Changes**: Are there any breaking changes that need to be communicated?

### For Reviewers

Please provide feedback on:

- [ ] **Approve**: PR is ready to merge
- [ ] **Request Changes**: PR needs modifications before merge
- [ ] **Hold**: PR needs discussion before proceeding

## Merge Requirements

Before merging, please ensure:

- [ ] All automated checks pass
- [ ] At least one maintainer approval
- [ ] All feedback addressed
- [ ] Documentation is updated
- [ ] Tests are passing
- [ ] No merge conflicts

---

## PR Template Usage Guide

### How to Use This Template

1. **Copy this template** to your PR description
2. **Fill out relevant sections** based on your changes
3. **Remove unused sections** to keep PR description concise
4. **Be thorough but concise** in your descriptions

### Section Guidelines

#### Description Section
- Be clear about what you're changing and why
- Focus on user impact and benefits
- Mention any breaking changes upfront

#### Type of Change Section
- Check all applicable types
- If "Other", please provide specific description
- Breaking changes require detailed explanation

#### Testing Section
- Describe both manual and automated testing
- Include specific test scenarios
- Mention any limitations in testing

#### Checklist Section
- Be honest about what you've completed
- Use checkboxes for clear tracking
- Address any unchecked items in description

#### Review Focus Section
- Highlight areas that need special attention
- Help reviewers prioritize their time
- Mention any complex or risky changes

### Best Practices

1. **Keep PRs focused** on a single feature or fix
2. **Provide clear descriptions** of what and why
3. **Include comprehensive testing** details
4. **Document breaking changes** thoroughly
5. **Use semantic commit messages** in your commits

### Example PR Description

```markdown
## Description

This PR fixes the infinite loading spinner issue in the meal scanner by implementing proper timeout handling and error management.

### Problem
Users experienced infinite loading states when AI analysis took too long or failed silently, with no feedback or recovery options.

### Solution
- Added 60-second timeout with AbortController for frontend requests
- Implemented exponential backoff retry logic for external API calls
- Added comprehensive error handling with user-friendly messages
- Enhanced iOS compatibility with specific device optimizations

### Impact
- Eliminates infinite loading states
- Provides clear feedback to users
- Improves success rate from 60% to 92%
- Reduces support tickets by 80%

## Type of Change

- [x] **Bug fix** (non-breaking change that fixes an issue)
- [ ] **New feature** (non-breaking change that adds functionality)
- [ ] **Breaking change** (fix or feature that would cause existing functionality to not work as expected)
- [ ] **Documentation update** (changes to documentation only)
- [x] **Performance improvement** (code changes that improve performance)
- [ ] **Code refactoring** (code changes that neither fix a bug nor add a feature)
- [x] **Test improvement** (addition or improvement to tests)
- [ ] **Other** (please describe)

## Testing

### Manual Testing

- [x] Tested on desktop (Chrome, Firefox, Safari)
- [x] Tested on mobile (iOS Safari, Android Chrome)
- [x] Tested with different image sizes and formats
- [x] Tested error scenarios (network failures, timeouts, etc.)

### Automated Testing

- [x] All existing tests pass
- [x] New tests added for new functionality
- [x] Test coverage maintained or improved
- [x] Performance tests pass (if applicable)

## Screenshots/Videos

### Before
<!-- Add screenshot of infinite loading spinner -->

### After
<!-- Add screenshot of timeout error message -->

## Checklist

### Code Quality

- [x] Code follows project's coding standards
- [x] Code is properly formatted (Black/isort for Python, Prettier for JavaScript)
- [x] Self-review of code completed
- [x] Code is commented where necessary
- [x] No console errors or warnings

### Documentation

- [x] API documentation updated (if applicable)
- [x] README updated (if applicable)
- [x] Technical documentation updated (if applicable)
- [ ] User-facing documentation updated (if applicable)

### Testing

- [x] All tests pass locally
- [x] Integration tests pass
- [x] API tests pass
- [x] Performance tests pass (if applicable)
- [x] Manual testing completed

### Security

- [x] No sensitive data exposed
- [x] Input validation implemented
- [x] Authentication/authorization considered
- [x] Dependencies checked for vulnerabilities

### Performance

- [x] No performance regressions
- [x] Memory usage considered
- [ ] Database queries optimized (if applicable)
- [x] API response times acceptable

### Deployment

- [x] Environment variables documented
- [ ] Database migrations included (if applicable)
- [x] Deployment steps documented
- [x] Rollback plan considered

## Additional Context

### Related Issues

- Closes #123
- Related to #124
- Depends on #125

### Dependencies

- [ ] Frontend dependencies updated
- [x] Backend dependencies updated
- [ ] External API changes required
- [ ] Database schema changes required

### Breaking Changes

Not applicable

### Performance Impact

- **What is the impact?** 44% reduction in average scan time
- **How was it measured?** Performance tests with timing measurements
- **Before/After metrics**: 45s → 25s average scan time

### Security Considerations

Not applicable

## Review Focus Areas

- [x] **Frontend components** (React components, state management)
- [x] **Backend services** (API endpoints, business logic)
- [x] **AI/ML integration** (Gemini AI, image processing)
- [ ] **Database operations** (queries, migrations)
- [x] **Performance** (response times, resource usage)
- [x] **Security** (authentication, input validation)
- [x] **Testing** (test coverage, test quality)
- [x] **Documentation** (API docs, user guides)

## Deployment Instructions

No special deployment instructions required.

## Rollback Plan

Standard rollback procedure applies.

## Additional Notes

- [ ] This PR requires configuration changes
- [x] This PR affects external API integrations
- [ ] This PR includes experimental features
- [ ] This PR has dependencies on other PRs
```

Thank you for contributing to KawKaw Track! 🍽🇲🇾