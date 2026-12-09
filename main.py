"""Make.fun contest entry script."""

import os
import pathlib

ENTRY_TEXT = 'Sell a Local SEO Fix Pack for $210 to independent HVAC and plumbing shops with 1-3 trucks. Day 1: the AI agent scrapes 150 Google Maps listings in nearby towns, flags shops with missing hours or under 10 reviews, and finds owner emails. Days 2-3: it drafts and sends 60 short audits, each showing one shop its exact gaps and lost search traffic, with a free sample fix. Day 4: follow up replies and close 5 shops. Day 5: send Stripe invoices; all 5 pay $210 upfront before work starts. Days 6-7: the agent writes optimized categories and descriptions, completes a citation audit, and delivers each pack plus review-request templates. Cost to start: $0, using free Maps, email, and Stripe. Math: 5 x $210 = $1,050 gross; Stripe fees 2.9% + $0.30 x 5 = $31.95; net $1,018.05 lands in week one. Start today: list 20 local shops with under 10 reviews.'
MAX_CHARS = 900


def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT and ENTRY_TEXT.strip()

    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    entry_file = out_path / 'entry.txt'
    entry_file.write_text(ENTRY_TEXT, encoding='utf-8')
    entry_file.chmod(0o644)

    print(len(ENTRY_TEXT))


if __name__ == '__main__':
    main()
