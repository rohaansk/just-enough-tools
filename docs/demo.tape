# Renders docs/demo.gif with charmbracelet/vhs. Run from the repo root:  vhs docs/demo.tape
Output docs/demo.gif

Set Shell "bash"
Set FontSize 15
Set Width 1280
Set Height 760
Set Padding 18
Set Theme "Catppuccin Mocha"
Set TypingSpeed 28ms

# Setup (hidden): use this checkout's picker, and make a small Next.js + Supabase + Sentry app in /tmp
Hide
Type "toolpick() { python3 $PWD/scripts/toolpick.py \"$@\"; }"
Enter
Type `rm -rf /tmp/demo-app && mkdir -p /tmp/demo-app && cd /tmp/demo-app`
Enter
Type `printf '{"dependencies":{"next":"15","react":"19","@supabase/supabase-js":"2","@sentry/nextjs":"8"}}' > package.json`
Enter
Type `printf 'NEXT_PUBLIC_SUPABASE_URL=\nSENTRY_DSN=\n' > .env.example && clear`
Enter
Show

# 1. A mixed task: some steps need no tool, some do
Type `toolpick task "refactor the auth module and test the signup page in a browser"`
Sleep 400ms
Enter
Sleep 7s
Type "clear"
Enter

# 2. A whole project
Type "toolpick scan ."
Sleep 400ms
Enter
Sleep 8s
