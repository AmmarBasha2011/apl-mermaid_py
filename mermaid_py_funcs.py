"""مولّد تلقائياً — مكتبة mermaid_py لـ APL.

مكتبة mermaid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mermaid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MERMAID_PY_FUNCS = {
    "ميرميد_بيتشارت_بي_تشارت": "mermaid.piechart.PieChart",
    "ميرميد_تسلسل_تسلسل_دياجرام": "mermaid.sequence.SequenceDiagram",
    "ميرميد_تسلسل_لوجيك_الت": "mermaid.sequence.logic.Alt",
    "ميرميد_تسلسل_لوجيك_باراليل": "mermaid.sequence.logic.Parallel",
    "ميرميد_تسلسل_لوجيك_بريك": "mermaid.sequence.logic.Break",
    "ميرميد_تسلسل_لوجيك_كريتيكال": "mermaid.sequence.logic.Critical",
    "ميرميد_تسلسل_لوجيك_لوب": "mermaid.sequence.logic.Loop",
    "ميرميد_تسلسل_لوجيك_لوجيك": "mermaid.sequence.logic.Logic",
    "ميرميد_تسلسل_لوجيك_وبتيونال": "mermaid.sequence.logic.Optional",
    "ميرميد_تسلسل_لينك_ارو_أنواع": "mermaid.sequence.link.ArrowTypes",
    "ميرميد_تسلسل_لينك_لينك": "mermaid.sequence.link.Link",
    "ميرميد_تسلسل_يليمينت_اكتور": "mermaid.sequence.element.Actor",
    "ميرميد_تسلسل_يليمينت_بارتيسيبانت": "mermaid.sequence.element.Participant",
    "ميرميد_تسلسل_يليمينت_بوكس": "mermaid.sequence.element.Box",
    "ميرميد_تسلسل_يليمينت_ريكت": "mermaid.sequence.element.Rect",
    "ميرميد_تسلسل_يليمينت_نوت": "mermaid.sequence.element.Note",
    "ميرميد_تسلسل_يليمينت_نوت_بوسيتيون": "mermaid.sequence.element.NotePosition",
    "ميرميد_جراف_جراف": "mermaid.graph.Graph",
    "ميرميد_جراف_جراف_ساف": "mermaid.graph.Graph.save",
    "ميرميد_ديريكتيون": "mermaid.Direction",
    "ميرميد_ريقدياجرام_ريكويريمينت_دياجرام": "mermaid.reqdiagram.RequirementDiagram",
    "ميرميد_ريقدياجرام_ريكويريمينت_ريسك": "mermaid.reqdiagram.requirement.Risk",
    "ميرميد_ريقدياجرام_ريكويريمينت_ريكويريمينت": "mermaid.reqdiagram.requirement.Requirement",
    "ميرميد_ريقدياجرام_ريكويريمينت_فيريفي_ميثود": "mermaid.reqdiagram.requirement.VerifyMethod",
    "ميرميد_ريقدياجرام_ريكويريمينت_نوع": "mermaid.reqdiagram.requirement.Type",
    "ميرميد_ريقدياجرام_لينك_لينك": "mermaid.reqdiagram.link.Link",
    "ميرميد_ريقدياجرام_يليمينت_يليمينت": "mermaid.reqdiagram.element.Element",
    "ميرميد_ستاتيدياجرام_أساس_أساس_ترانسيتيون": "mermaid.statediagram.base.BaseTransition",
    "ميرميد_ستاتيدياجرام_ترانسيتيون_اربط": "mermaid.statediagram.transition.Join",
    "ميرميد_ستاتيدياجرام_ترانسيتيون_ترانسيتيون": "mermaid.statediagram.transition.Transition",
    "ميرميد_ستاتيدياجرام_ترانسيتيون_تشويك": "mermaid.statediagram.transition.Choice",
    "ميرميد_ستاتيدياجرام_ترانسيتيون_فورك": "mermaid.statediagram.transition.Fork",
    "ميرميد_ستاتيدياجرام_حالة_بدء": "mermaid.statediagram.state.Start",
    "ميرميد_ستاتيدياجرام_حالة_حالة": "mermaid.statediagram.state.State",
    "ميرميد_ستاتيدياجرام_حالة_دياجرام": "mermaid.statediagram.StateDiagram",
    "ميرميد_ستاتيدياجرام_حالة_كومبوسيت": "mermaid.statediagram.state.Composite",
    "ميرميد_ستاتيدياجرام_حالة_كونكورينت": "mermaid.statediagram.state.Concurrent",
    "ميرميد_ستاتيدياجرام_حالة_نهاية": "mermaid.statediagram.state.End",
    "ميرميد_ستيل_ستيل": "mermaid.style.Style",
    "ميرميد_فلوتشارت_فلو_تشارت": "mermaid.flowchart.FlowChart",
    "ميرميد_فلوتشارت_لينك_لينك": "mermaid.flowchart.link.Link",
    "ميرميد_فلوتشارت_لينك_لينك_رأس": "mermaid.flowchart.link.LinkHead",
    "ميرميد_فلوتشارت_لينك_لينك_شاب": "mermaid.flowchart.link.LinkShape",
    "ميرميد_فلوتشارت_نود_نود": "mermaid.flowchart.node.Node",
    "ميرميد_فلوتشارت_نود_نود_شاب": "mermaid.flowchart.node.NodeShape",
    "ميرميد_كونفيجوراتيون_إعداد": "mermaid.configuration.Config",
    "ميرميد_كونفيجوراتيون_ثيميس": "mermaid.configuration.Themes",
    "ميرميد_ميندماب_ليفيل_ليفيل": "mermaid.mindmap.level.Level",
    "ميرميد_ميندماب_ليفيل_ليفيل_أضف_تشيلد": "mermaid.mindmap.level.Level.add_child",
    "ميرميد_ميندماب_ليفيل_ليفيل_شاب": "mermaid.mindmap.level.LevelShape",
    "ميرميد_ميندماب_ليفيل_ليفيل_قائمة_نص": "mermaid.mindmap.level.Level.list_str",
    "ميرميد_ميندماب_ليفيل_ليفيل_قائمة_نص_إلى_نص": "mermaid.mindmap.level.Level.list_str_to_str",
    "ميرميد_ميندماب_ميندماب": "mermaid.mindmap.Mindmap",
    "ميرميد_وتيلس_حمّل": "mermaid.utils.load",
    "ميرميد_وتيلس_نص_إلى_سناك_كاس": "mermaid.utils.text_to_snake_case",
    "ميرميد_وسيرجاورني_اكتور_اكتور": "mermaid.userjourney.actor.Actor",
    "ميرميد_وسيرجاورني_تاسك_تاسك": "mermaid.userjourney.task.Task",
    "ميرميد_وسيرجاورني_سيكتيون_سيكتيون": "mermaid.userjourney.section.Section",
    "ميرميد_وسيرجاورني_وسير_جاورني": "mermaid.userjourney.UserJourney",
    "ميرميد_يردياجرام_ER_دياجرام": "mermaid.erdiagram.ERDiagram",
    "ميرميد_يردياجرام_لينك_لينك": "mermaid.erdiagram.link.Link",
    "ميرميد_يردياجرام_ينتيتي_ينتيتي": "mermaid.erdiagram.entity.Entity",
    "ميرميد_يردياجرام_ينتيتي_ينتيتي_أضف_اتريبوت": "mermaid.erdiagram.entity.Entity.add_attribute",
    "ميرميد_يردياجرام_ينتيتي_ينتيتي_بويلد_اتريبوتيس": "mermaid.erdiagram.entity.Entity.build_attributes",
    "ميرميد_يردياجرام_ينتيتي_ينتيتي_حدّث_اتريبوتيس": "mermaid.erdiagram.entity.Entity.update_attributes",
    "ميرميد_يكون_يكون": "mermaid.icon.Icon",
}

MERMAID_PY_CONSTS = {
}

IMPORT_MODULES = ['mermaid', 'mermaid.configuration', 'mermaid.erdiagram', 'mermaid.erdiagram.entity', 'mermaid.erdiagram.link', 'mermaid.flowchart', 'mermaid.flowchart.link', 'mermaid.flowchart.node', 'mermaid.graph', 'mermaid.icon', 'mermaid.mindmap', 'mermaid.mindmap.level', 'mermaid.piechart', 'mermaid.reqdiagram', 'mermaid.reqdiagram.element', 'mermaid.reqdiagram.link', 'mermaid.reqdiagram.requirement', 'mermaid.sequence', 'mermaid.sequence.element', 'mermaid.sequence.link', 'mermaid.sequence.logic', 'mermaid.statediagram', 'mermaid.statediagram.base', 'mermaid.statediagram.state', 'mermaid.statediagram.transition', 'mermaid.style', 'mermaid.userjourney', 'mermaid.userjourney.actor', 'mermaid.userjourney.section', 'mermaid.userjourney.task', 'mermaid.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mermaid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MERMAID_PY_HELP = [
    "# mermaid_py - مكتبة mermaid للغة APL",
]

_MERMAID_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mermaid_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MERMAID_PY_CONSTS:
        return MERMAID_PY_CONSTS[word]
    if word in MERMAID_PY_FUNCS:
        return MERMAID_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MERMAID_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MERMAID_PY_TOKEN.sub(_mermaid_py_replace, text)
