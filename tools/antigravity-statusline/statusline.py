#!/usr/bin/env python3
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys

ANSI_RE = re.compile(r"\[[0-9;]*[a-zA-Z]")

def strip_ansi(s):
    return ANSI_RE.sub('', s)

def get_git_info(cwd):
    try:
        res = subprocess.run(
            ['git', '-C', cwd, 'status', '--porcelain', '-b'],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=0.6
        )
        if res.returncode != 0:
            return None, False, ''
        lines = res.stdout.splitlines()
        if not lines:
            return None, False, ''
        header = lines[0]
        dirty = len(lines) > 1
        branch = header[3:].split('...')[0].strip()
        diff_str = ''
        if 'ahead' in header:
            m = re.search(r'ahead (\d+)', header)
            if m:
                diff_str += f'↑{m.group(1)}'
        if 'behind' in header:
            m = re.search(r'behind (\d+)', header)
            if m:
                diff_str += f'↓{m.group(1)}'
        return branch, dirty, diff_str
    except Exception:
        try:
            head_path = os.path.join(cwd, '.git', 'HEAD')
            if os.path.exists(head_path):
                with open(head_path, 'r') as f:
                    ref = f.read().strip()
                branch = ref.split('/')[-1] if ref.startswith('ref: refs/heads/') else ref[:7]
                return branch, False, ''
        except Exception:
            pass
        return None, False, ''

DIMC = '[90m'

def get_worktree_name(cwd):
    try:
        res = subprocess.run(
            ['git', '-C', cwd, 'rev-parse', '--path-format=absolute', '--git-dir', '--git-common-dir', '--show-toplevel'],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, timeout=0.6
        )
        lines = res.stdout.splitlines()
        if res.returncode == 0 and len(lines) >= 3:
            git_dir, common_dir, top = lines[:3]
            if os.path.realpath(git_dir) != os.path.realpath(common_dir):
                return os.path.basename(top.rstrip('/'))
    except Exception:
        pass
    return ''

def get_rtk_stats():
    db_path = os.path.expanduser('~/.local/share/rtk/history.db')
    if not os.path.exists(db_path):
        return None
    try:
        con = sqlite3.connect(f'file:{db_path}?mode=ro', uri=True)
        cur = con.cursor()
        cur.execute('SELECT SUM(saved_tokens), SUM(input_tokens) FROM commands')
        row = cur.fetchone()
        con.close()
        if row and row[0] and row[1]:
            saved, total = row[0], row[1]
            pct = (saved / total) * 100 if total > 0 else 0
            return f'-{pct:.0f}% ({saved} tok)'
        return None
    except Exception:
        return None

def format_tokens(n):
    if n is None:
        return '0'
    if n >= 1_000_000:
        return f'{n / 1_000_000:.1f}M'
    if n >= 1_000:
        return f'{n / 1_000:.1f}k'
    return str(n)

def make_bar(pct, width=10):
    pct = max(0.0, min(100.0, pct))
    filled = int(round((pct / 100.0) * width))
    empty = width - filled
    return '▰' * filled + '▱' * empty

def format_duration(seconds):
    if not seconds or seconds <= 0:
        return ''
    days = seconds // 86400
    hours = (seconds % 86400) // 3600
    mins = (seconds % 3600) // 60
    if days > 0:
        return f'{days}d{hours}h'
    if hours > 0:
        return f'{hours}h{mins:02d}m'
    return f'{mins}m'

def get_color_for_pct(pct):
    if pct > 50:
        return '\033[92m'
    elif pct >= 20:
        return '\033[93m'
    return '\033[91m'

def main():
    raw = sys.stdin.read()
    data = {}
    if raw.strip():
        try:
            data = json.loads(raw)
            debug_path = os.path.expanduser('~/.gemini/antigravity-cli/last_statusline_input.json')
            with open(debug_path, 'w') as f:
                f.write(raw)
        except Exception:
            pass

    state_raw = str(data.get('agent_state', 'idle')).lower()
    if 'think' in state_raw:
        state_badge = '[1;96m⚡ THINKING[0m'
    elif 'tool' in state_raw or 'work' in state_raw:
        state_badge = '[1;93m⚙ WORKING[0m'
    elif 'edit' in state_raw or 'write' in state_raw:
        state_badge = '[1;95m✍ EDITING[0m'
    else:
        state_badge = '[1;92m● IDLE[0m'

    model_obj = data.get('model', {})
    if isinstance(model_obj, dict):
        model_name = model_obj.get('display_name') or model_obj.get('id') or 'Gemini'
    else:
        model_name = str(model_obj) or 'Gemini'

    effort = data.get('effort') or data.get('reasoning_effort')
    if effort:
        model_str = f'[1;97m{model_name}[0m [90m({effort})[0m'
    else:
        model_str = f'[1;97m{model_name}[0m'

    ctx = data.get('context_window', {})
    pct = None
    if isinstance(ctx, dict):
        pct = ctx.get('used_percentage')
        if pct is not None and pct <= 1.0 and pct > 0:
            pct = pct * 100.0
        used_tokens = ctx.get('current_tokens') or (ctx.get('total_input_tokens', 0) + ctx.get('total_output_tokens', 0))
        max_tokens = ctx.get('context_window_size') or ctx.get('max_tokens')
    else:
        used_tokens = 0
        max_tokens = None

    if pct is None and max_tokens and used_tokens:
        pct = (used_tokens / max_tokens) * 100.0
    if pct is None:
        pct = 0.0

    bar = make_bar(pct, width=10)
    if pct < 50:
        bar_color = '[92m'
    elif pct < 80:
        bar_color = '[93m'
    else:
        bar_color = '[91m'

    if max_tokens:
        ctx_str = f'{DIMC}ctx[0m {bar_color}{bar} {pct:.0f}%[0m [90m({format_tokens(used_tokens)}/{format_tokens(max_tokens)})[0m'
    elif used_tokens:
        ctx_str = f'{DIMC}ctx[0m {bar_color}{bar} {pct:.0f}%[0m [90m({format_tokens(used_tokens)})[0m'
    else:
        ctx_str = f'{DIMC}ctx[0m {bar_color}{bar} {pct:.0f}%[0m'

    cwd = data.get('cwd') or data.get('workspace', {}).get('current_dir') or os.getcwd()
    vcs = data.get('vcs', {})
    branch = None
    dirty = False
    diff_str = ''
    if isinstance(vcs, dict) and vcs.get('branch'):
        branch = vcs.get('branch')
        dirty = bool(vcs.get('dirty'))
    if not branch:
        branch, dirty, diff_str = get_git_info(cwd)

    if branch:
        dirty_flag = '[1;93m*[0m' if dirty else ''
        diff_flag = f' [36m{diff_str}[0m' if diff_str else ''
        git_str = f'[35m {branch}[0m{dirty_flag}{diff_flag}'
    else:
        git_str = ''

    home = os.path.expanduser('~')
    display_dir = cwd.replace(home, '~')
    wt_name = get_worktree_name(cwd)
    if wt_name:
        dir_str = f'[36m🌳 {wt_name}[0m'
    else:
        dir_str = f'[34m📁 {os.path.basename(cwd) or display_dir}[0m'

    quota = data.get('quota')
    quota_5h_str = ''
    quota_wk_str = ''
    if isinstance(quota, dict):
        model_str_lower = str(data.get('model', '')).lower()
        is_3p = any(k in model_str_lower for k in ['claude', 'gpt', 'o1', 'o3', 'sonnet', 'haiku', 'opus', '3p'])
        q_5h = (quota.get('3p-5h') if is_3p and quota.get('3p-5h') else quota.get('gemini-5h')) or quota.get('gemini-5h') or quota.get('3p-5h')
        q_wk = (quota.get('3p-weekly') if is_3p and quota.get('3p-weekly') else quota.get('gemini-weekly')) or quota.get('gemini-weekly') or quota.get('3p-weekly')

        if isinstance(q_5h, dict) and 'remaining_fraction' in q_5h:
            pct_5h = q_5h['remaining_fraction'] * 100.0
            col_5h = get_color_for_pct(pct_5h)
            rem_sec_5h = q_5h.get('reset_in_seconds', 0)
            time_str = f' ⏳{format_duration(rem_sec_5h)}' if rem_sec_5h > 0 else ''
            quota_5h_str = f'[90m⚡ 5h:[0m {col_5h}{pct_5h:.0f}%[0m{time_str}'

        if isinstance(q_wk, dict) and 'remaining_fraction' in q_wk:
            pct_wk = q_wk['remaining_fraction'] * 100.0
            col_wk = get_color_for_pct(pct_wk)
            quota_wk_str = f'[90mWk:[0m {col_wk}{pct_wk:.0f}%[0m'

    rtk_stat = get_rtk_stats()
    rtk_str = f'[32m🛡 RTK: {rtk_stat}[0m' if rtk_stat else ''

    term_cols = data.get('terminal_width')
    if not term_cols:
        try:
            if sys.stdout.isatty():
                term_cols = os.get_terminal_size().columns
            else:
                term_cols = 140
        except Exception:
            term_cols = 140

    items = [
        state_badge,
        f'🤖 {model_str}',
        f'{ctx_str}',
        quota_5h_str,
        quota_wk_str,
        git_str,
        dir_str,
        rtk_str
    ]

    items = [it for it in items if it]
    sep = ' [90m┃[0m '

    while items and len(strip_ansi(sep.join(items))) > term_cols:
        if rtk_str and rtk_str in items:
            items.remove(rtk_str)
            rtk_str = ''
        elif quota_wk_str and quota_wk_str in items:
            items.remove(quota_wk_str)
            quota_wk_str = ''
        elif dir_str and dir_str in items:
            items.remove(dir_str)
            dir_str = ''
        elif git_str and git_str in items:
            items.remove(git_str)
            git_str = ''
        elif quota_5h_str and quota_5h_str in items:
            items.remove(quota_5h_str)
            quota_5h_str = ''
        else:
            break

    print(sep.join(items))

if __name__ == '__main__':
    main()
