# skill-frontend.md — Next.js Frontend Implementation Guide
## AI Blog Generator SaaS Platform

---

# 1. PURPOSE OF THIS FILE

This document defines the **complete frontend implementation guide** for the AI Blog Generator SaaS platform.

It includes:
- Next.js App Router structure
- UI pages and components
- Workspace chat UI
- Blog rendering system
- Authentication flow
- State management
- API integration rules

This is a **production-ready frontend blueprint**.

---

# 2. FRONTEND STACK

- Framework: Next.js (App Router)
- Language: TypeScript
- Styling: Tailwind CSS
- State: React Query
- Auth: HTTP-only JWT cookies
- UI Style: SaaS + Gemini-like chat interface

---

# 3. CORE FRONTEND PRINCIPLES

## Rules
- No AI logic on frontend
- No direct LLM calls
- All data comes from backend APIs
- Workspace must feel like chat (Gemini style)
- Blogs must be SEO readable + structured

---

# 4. PROJECT STRUCTURE

app/

```
app/
├── layout.tsx
├── page.tsx (Landing)
│
├── login/
│   └── page.tsx
│
├── signup/
│   └── page.tsx
│
├── workspace/
│   └── page.tsx
│
├── blogs/
│   ├── page.tsx
│   └── [id]/page.tsx
│
components/
├── Navbar.tsx
├── Sidebar.tsx
├── ChatInput.tsx
├── BlogCard.tsx
├── BlogRenderer.tsx
├── Loader.tsx
├── AuthGuard.tsx
│
lib/
├── api.ts
├── auth.ts
├── hooks.ts
```

---

# 5. AUTH SYSTEM

## Flow

1. User signs up
2. Backend sets HTTP-only JWT cookie
3. Frontend calls `/me` endpoint
4. If valid → allow access
5. If invalid → redirect to login

---

## Auth Guard

```tsx
export function AuthGuard({ children }) {
  const { data, isLoading } = useMe()

  if (isLoading) return <Loader />
  if (!data) redirect('/login')

  return children
}
```

---

# 6. PAGES

---

## 6.1 LANDING PAGE (/)

### Sections
- Hero section (AI Blog Generator pitch)
- SEO vs AEO vs GEO explanation
- Agent pipeline visual
- Competitor comparison
- CTA: “Start Free”

---

## 6.2 SIGNUP PAGE

Fields:
- email
- password
- brand name

On success:
→ redirect to workspace

---

## 6.3 LOGIN PAGE

Fields:
- email
- password

On success:
→ workspace

---

# 7. WORKSPACE (CORE UI)

This is the **main product interface**.

---

## Layout

```
------------------------------------------------
| Navbar (Blogs | Logout)                      |
------------------------------------------------
|                                              |
|                                              |
|        Chat / Conversation Area              |
|                                              |
|                                              |
------------------------------------------------
| Input Box (Gemini-style) + Send Button       |
------------------------------------------------
```

---

## Behavior

### Input supports:
- Topic ("best running shoes 2026")
- URL (auto-detected)

---

## Chat Flow

1. User submits input
2. Show loading state
3. Call backend:
   POST /workspace/generate
4. Receive blog
5. Render blog preview instantly

---

## Chat Input Component

```tsx
<ChatInput
  onSend={(value) => generateBlog(value)}
/>
```

---

# 8. BLOG HISTORY PAGE (/blogs)

## Features
- Grid layout
- Blog cards
- Pagination (future)

---

## Blog Card

Shows:
- Image
- Title
- Date
- Excerpt

---

## Click Behavior
→ open /blogs/[id]

---

# 9. BLOG DETAIL PAGE

## Layout

```
[Header Image]
[Title]
[Meta Description]

[Blog Content]

[FAQ Section]
```

---

## Blog Rendering Rules

- Must support markdown
- Must render headings properly
- Must highlight FAQ section
- Must show meta description at bottom

---

## Blog Renderer Component

```tsx
export function BlogRenderer({ content }) {
  return (
    <div className="prose max-w-4xl">
      <Markdown>{content}</Markdown>
    </div>
  )
}
```

---

# 10. STATE MANAGEMENT

## React Query Usage

### Example: Generate Blog

```ts
const generateBlog = useMutation({
  mutationFn: async (input: string) => {
    const res = await api.post('/workspace/generate', { input })
    return res.data
  }
})
```

---

# 11. API LAYER

## lib/api.ts

```ts
import axios from "axios"

export const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
  withCredentials: true
})
```

---

# 12. LOADING STATES

## Rules
- One global spinner during blog generation
- No multiple loaders
- Smooth UX like ChatGPT/Gemini

---

# 13. ERROR HANDLING

| Case | UI Behavior |
|------|------------|
| Login fails | show error toast |
| API fails | retry button |
| Blog fails | show error state |

---

# 14. SECURITY RULES

- No API keys in frontend
- JWT only via HTTP-only cookies
- Protected routes via AuthGuard

---

# 15. UX RULES

- Workspace must feel like chat AI
- Minimal UI noise
- Focus on content generation
- Blogs must look publish-ready

---

# 16. PERFORMANCE RULES

- Lazy load blog pages
- Cache blog list
- Avoid re-fetching workspace state

---

# 17. COMPLETION CRITERIA

Frontend is complete when:

- Landing page fully functional
- Auth system working
- Workspace chat generates blogs
- Blog history displays correctly
- Blog detail page renders properly
- Protected routes enforced

