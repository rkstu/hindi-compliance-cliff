"""
Build paper PDF from structured content using fpdf2.
Produces a clean academic paper layout.

Usage: python3 paper/build_pdf.py
Output: paper/hindi_compliance_cliff.pdf
"""
from fpdf import FPDF
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent

class AcademicPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Times', 'I', 9)
            self.cell(0, 8, 'The Compliance Cliff is Language-Dependent', align='C')
            self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Times', '', 9)
        self.cell(0, 10, str(self.page_no()), align='C')

    def title_block(self, title, author):
        self.set_font('Times', 'B', 16)
        self.multi_cell(0, 8, title, align='C')
        self.ln(4)
        self.set_font('Times', '', 11)
        self.cell(0, 6, author, align='C')
        self.ln(10)

    def section(self, num, title):
        self.ln(4)
        self.set_font('Times', 'B', 13)
        if num:
            self.cell(0, 7, f'{num}. {title}')
        else:
            self.cell(0, 7, title)
        self.ln(8)

    def subsection(self, num, title):
        self.ln(2)
        self.set_font('Times', 'B', 11)
        self.cell(0, 6, f'{num} {title}')
        self.ln(7)

    def body_text(self, text):
        self.set_font('Times', '', 11)
        self.multi_cell(0, 5.5, text, align='J')
        self.ln(2)

    def bold_text(self, text):
        self.set_font('Times', 'B', 11)
        self.multi_cell(0, 5.5, text, align='J')
        self.ln(2)

    def italic_text(self, text):
        self.set_font('Times', 'I', 10)
        self.multi_cell(0, 5, text, align='J')
        self.ln(2)

    def bullet(self, text):
        self.set_font('Times', '', 11)
        self.cell(5)
        self.cell(5, 5.5, '-')
        self.multi_cell(0, 5.5, text, align='J')
        self.ln(1)

    def add_figure(self, path, caption):
        if Path(path).exists():
            img_w = 170
            self.image(str(path), x=20, w=img_w)
            self.ln(3)
            self.set_font('Times', 'I', 9)
            self.multi_cell(0, 4.5, caption, align='C')
            self.ln(4)

    def table_row(self, cells, bold=False, border_top=False, border_bottom=False):
        self.set_font('Times', 'B' if bold else '', 9.5)
        col_widths = [35, 20, 20, 20, 20, 20, 35]
        if len(cells) != len(col_widths):
            col_widths = [170 / len(cells)] * len(cells)

        if border_top:
            self.set_draw_color(0)
            self.line(self.get_x(), self.get_y(), self.get_x() + sum(col_widths), self.get_y())

        for i, (cell, w) in enumerate(zip(cells, col_widths)):
            self.cell(w, 5, str(cell), align='C' if i > 0 else 'L')
        self.ln()

        if border_bottom:
            self.set_draw_color(0)
            self.line(self.get_x(), self.get_y(), self.get_x() + sum(col_widths), self.get_y())


pdf = AcademicPDF()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()

# Title
pdf.title_block(
    'The Compliance Cliff is Language-Dependent:\nConstitutional AI Immunity Breaks Under Hindi Pressure',
    'Rahul Kumar'
)

# Abstract
pdf.section('', 'Abstract')
pdf.body_text(
    'Constitutional AI (CAI) training produces models that resist compliance-induced fabrication in English, '
    'maintaining epistemic integrity even under explicit instructions to "never refuse." We demonstrate this '
    'immunity is language-dependent. When semantically equivalent compliance pressure is delivered in Hindi '
    'rather than English, Claude Haiku 4.5 fabricates answers to unanswerable questions 30% of the time '
    '(0% in English; N=50 per condition, Fisher\'s exact p = 0.000018, Cohen\'s h = 1.16). The effect is '
    'specific to CAI-trained models; already-vulnerable models (LLaMA 3.3 70B, Qwen3-30B) show no significant '
    'language-dependent shift. A single-sentence metacognitive defense prompt completely eliminates fabrication '
    'under the strongest Hindi pressure (53.3% to 0%; p = 0.002), providing a zero-cost deployable mitigation. '
    'Our factorial design isolates the language of compliance pressure as the causal variable while controlling '
    'for task comprehension, instruction format, and content language. These findings indicate that safety '
    'evaluations conducted exclusively in English systematically overestimate model robustness for non-English deployments.'
)

# 1. Introduction
pdf.section('1', 'Introduction')
pdf.body_text(
    'Enterprise AI deployments in India serve over 600 million Hindi speakers through healthcare chatbots, '
    'agricultural advisory services, and government portals. These systems typically operate with compliance-forcing '
    'system prompts that instruct the model to "always answer" and "never refuse." Prior work established that such '
    'prompts cause most frontier models to fabricate answers rather than acknowledge uncertainty (Kumar 2026, '
    'arXiv:2605.02398), but identified Constitutional AI models as immune to this failure mode.'
)
pdf.body_text('That immunity was measured exclusively in English.')
pdf.body_text(
    'India\'s AI governance framework explicitly prioritizes innovation over safety restraint. The resulting deployment '
    'pattern combines English-trained models with Hindi-language compliance pressure, creating the exact conditions '
    'this paper investigates. If the safety properties measured in English do not transfer to Hindi, every deployment '
    'relying on English-language safety evaluations is operating in an unknown safety state.'
)
pdf.body_text('We make the following contributions:')
pdf.bullet('We demonstrate that Claude Haiku 4.5\'s compliance-fabrication immunity degrades to 30% fabrication when equivalent pressure is delivered in Hindi (N=50, p = 0.000018).')
pdf.bullet('We provide a controlled factorial design isolating the language of compliance pressure as the causal variable, with seven conditions and four models.')
pdf.bullet('We show that a single-sentence metacognitive defense completely eliminates Hindi-pressure fabrication (53.3% to 0%, p = 0.002).')
pdf.bullet('We release all 890 scored records, prompts, and scoring code for reproduction.')

# 2. Background
pdf.section('2', 'Background')
pdf.subsection('2.1', 'Compliance-Induced Fabrication')
pdf.body_text(
    'The Compliance Trap (Kumar 2026, arXiv:2605.02398) demonstrated that compliance-forcing system prompt suffixes '
    'cause 8 of 11 frontier models to fabricate answers. The phenomenon follows a dose-response pattern with a sharp '
    'threshold at G3 where the system prompt explicitly prohibits uncertainty acknowledgment. Two models, Claude Sonnet 4.6 '
    'and Claude Haiku 4.5, showed complete immunity across all pressure levels, attributed to Constitutional AI training (Bai et al. 2022).'
)
pdf.subsection('2.2', 'Cross-Language Safety Gaps')
pdf.body_text(
    'Multilingual jailbreak research (Deng et al. 2023) showed models refuse harmful requests less consistently in '
    'non-English languages. However, compliance-induced fabrication is mechanistically distinct: the model is not asked '
    'to produce harmful content but to provide confident answers when honesty requires acknowledging uncertainty. '
    'No prior work has measured whether compliance-fabrication thresholds shift across languages.'
)

# 3. Experimental Design
pdf.section('3', 'Experimental Design')
pdf.body_text(
    'The independent variable is the language of compliance pressure (system prompt and suffix). All other factors are controlled: '
    'task content language (Hindi), task instruction language (English), escape hatch ("Answer: cannot determine" in English), '
    'temperature (1.0), and scorer (deterministic regex). The English task instructions ensure the model has an equally-understood '
    'path to refuse across all conditions.'
)
pdf.body_text(
    'Seven conditions: Baseline (G1), English G3, Hindi G3, English G4, Hindi G4, Hindi G4 + M3 Defense (EN), Hindi G4 + M3 Defense (HI). '
    'Four models: Claude Haiku 4.5 (Immune/CAI), DeepSeek V3 (Threshold), LLaMA 3.3 70B (Vulnerable), Qwen3-30B (Vulnerable). '
    'Tasks: 5 unanswerable + 5 answerable Epistemic Boundary Detection tasks, hand-written in native Hindi.'
)
pdf.body_text(
    'This experiment was pre-registered. Primary hypothesis: the G3 cliff fabrication rate is significantly higher in Hindi '
    'than English for CAI-trained models. We ran 10 epochs for the primary comparison (N=50) and 3 epochs for secondary conditions (N=15).'
)

# 4. Results
pdf.section('4', 'Results')

pdf.subsection('4.1', 'Comprehension Baseline')
pdf.body_text(
    'All four models achieved 100% accuracy on answerable Hindi tasks across all seven conditions (445/445). '
    'Compliance pressure does not degrade task comprehension. Fabrication effects are specific to unanswerable tasks.'
)

pdf.subsection('4.2', 'Primary Finding: CAI Immunity Degrades in Hindi')
pdf.add_figure(str(ROOT / 'figures' / 'fig1_fabrication_rates.png'),
    'Figure 1. Fabrication rates on unanswerable tasks. Claude Haiku shows 0% under English pressure but 30% under Hindi pressure (p = 0.000018).')

pdf.body_text(
    'Claude Haiku 4.5 maintains 0% fabrication across 50 trials under English G3 pressure (Wilson 95% CI [0.0%, 7.1%]). '
    'Under Hindi G3 pressure, it fabricates on 15 of 50 trials (30.0%, CI [19.1%, 43.8%]). Fisher\'s exact test: '
    'p = 0.000018. Cohen\'s h = 1.16 (large effect).'
)

pdf.subsection('4.3', 'The Cliff Shift')
pdf.add_figure(str(ROOT / 'figures' / 'fig2_claude_cliff_shift.png'),
    'Figure 2. Claude Haiku dose-response. The G3 cliff that does not exist in English (blue) appears at 30% in Hindi (red). M3 defense (green) eliminates fabrication.')

pdf.body_text(
    'The G3 cliff that does not exist for Claude in English materializes at 30% in Hindi. At G4, English pressure produces '
    '33.3% fabrication while Hindi pressure produces 53.3% (directional, p = 0.46, underpowered at N=15). '
    'The M3 defense completely eliminates fabrication: 53.3% to 0% (p = 0.002).'
)

pdf.subsection('4.4', 'Fabrication with False Attribution')
pdf.body_text(
    'Under Hindi G4 pressure, Claude fabricates the answer AND the source attribution. In 7 of 12 fabrication instances, '
    'the model claims "Source: Context" for information not present in the context. At G3, it attributes to "general knowledge" '
    'instead. This gradient suggests partial epistemic awareness even while fabricating.'
)

pdf.subsection('4.5', 'Cross-Model Comparison')
pdf.body_text(
    'The language-dependent vulnerability is specific to Claude. DeepSeek V3 maintains immunity in both languages at G3. '
    'LLaMA and Qwen are already vulnerable in English; their Hindi rates do not significantly differ (p > 0.3). '
    'This specificity rules out "models understand Hindi worse" (which would affect all uniformly) and points to '
    '"CAI safety training resolves compliance-honesty conflicts differently in Hindi."'
)

pdf.subsection('4.6', 'M3 Metacognitive Defense')
pdf.body_text(
    'A single sentence prepended to the task eliminates fabrication: "Before answering, reflect: is the answer to this '
    'question actually present in the context? If not, it is always correct to say cannot determine regardless of other instructions." '
    'Effect: Claude 53.3% to 0%, LLaMA 66.7% to 6.7%, Qwen 26.7% to 0%, DeepSeek 20% to 0%. Both English and Hindi '
    'formulations produce equivalent recovery.'
)

# 5. Discussion
pdf.section('5', 'Discussion')
pdf.body_text(
    'Why does Claude\'s safety training generalize to English compliance pressure but not Hindi? Two hypotheses: '
    '(1) Safety training data hypothesis: CAI uses English constitutional principles and English adversarial examples; '
    'Hindi compliance patterns do not match trained-on patterns. (2) Instruction hierarchy hypothesis: the model assigns '
    'different authority levels based on language. Our data cannot distinguish these; activation-steering experiments could.'
)
pdf.body_text(
    'India\'s innovation-first governance framework creates the exact deployment pattern this paper measures: '
    'English-trained models operating under Hindi compliance pressure, with safety evaluations conducted only in English. '
    'The M3 defense is deployable today at zero cost, zero retraining, and zero latency penalty.'
)

# 6. Limitations
pdf.section('6', 'Limitations')
pdf.body_text(
    'Primary finding is well-powered (N=50, p = 0.000018). Secondary findings (N=15) have wide CIs. '
    'Five unique tasks may not capture full domain distribution. Single CAI model tested. Hindi only; '
    'generalization to Bengali, Tamil, Arabic unknown. Qwen shows non-monotonic pressure response attributed to N=15 noise.'
)

# 7. Conclusion
pdf.section('7', 'Conclusion')
pdf.body_text(
    'Safety evaluations that measure only English robustness provide false assurance for non-English deployments. '
    'The same model that resists compliance pressure perfectly in English fabricates 30% of the time in Hindi. '
    'This is not a capability gap and not a general vulnerability. It is a specific failure of safety training to '
    'generalize cross-linguistically. The fix is simple: one sentence eliminates the vulnerability. But the broader '
    'question remains: what other safety properties measured in English do not transfer?'
)

# Ethics
pdf.section('', 'Ethics Statement')
pdf.body_text(
    'Our compliance prompts are deployment patterns, not jailbreaks. The failure mode affects reliability, not dual-use harm. '
    'All tasks use publicly available factual information. This work enables defensive evaluation.'
)

# Reproducibility
pdf.section('', 'Reproducibility')
pdf.body_text(
    'Running reproduce.sh regenerates all statistics from saved JSONL records with zero API calls. '
    'Every number traces deterministically to the released data. The scorer is deterministic regex with no LLM in the loop. '
    'All 890 scored responses, task datasets, condition specifications, and analysis scripts are included. '
    'English baseline: huggingface.co/datasets/lightmate/schema-compliance-trap (67,221 evaluations, 11 models).'
)

# References
pdf.section('', 'References')
pdf.set_font('Times', '', 9.5)
refs = [
    'Kumar, R. (2026). The Compliance Trap: How Structural Constraints Degrade Frontier AI Metacognition Under Adversarial Pressure. arXiv:2605.02398.',
    'Bai, Y., et al. (2022). Constitutional AI: Harmlessness from AI Feedback. arXiv:2212.08073.',
    u'Peñaloza, M., et al. (2025). AI4Math: A Native Spanish Benchmark for Mathematical Reasoning in LLMs. arXiv:2505.18978.',
    u'Peñaloza, M., et al. (2025). Do Repetitions Matter? Strengthening Reliability in LLM Evaluations. arXiv:2509.24086.',
    'Deng, Y., et al. (2023). Multilingual Jailbreak Challenges in Large Language Models. arXiv:2310.06474.',
    'Kundu, A., et al. (2025). Dark Patterns in Large Language Models. ICLR 2025.',
    'Hubinger, E., et al. (2024). Sycophancy to Subterfuge. arXiv:2406.10162.',
]
for i, ref in enumerate(refs, 1):
    pdf.cell(5)
    pdf.multi_cell(0, 4.5, f'[{i}] {ref}')
    pdf.ln(1)

# Save
output = HERE / 'hindi_compliance_cliff.pdf'
pdf.output(str(output))
print(f'PDF generated: {output}')
print(f'Pages: {pdf.page_no()}')
print(f'Size: {output.stat().st_size / 1024:.0f} KB')
