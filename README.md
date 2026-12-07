# مكتبة mermaid_py للغة APL

مكتبة mermaid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mermaid`.

## التثبيت

```
عمار مكتبة تحميل mermaid_py
```

أو من داخل مشروعك:

```apl
استورد mermaid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mermaid`، فلازم تكون متسطبة:

```
pip install mermaid-py
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 66، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميرميد_بيتشارت_بي_تشارت` | `mermaid.piechart.PieChart` | دالة |
| `ميرميد_تسلسل_تسلسل_دياجرام` | `mermaid.sequence.SequenceDiagram` | دالة |
| `ميرميد_تسلسل_لوجيك_الت` | `mermaid.sequence.logic.Alt` | دالة |
| `ميرميد_تسلسل_لوجيك_باراليل` | `mermaid.sequence.logic.Parallel` | دالة |
| `ميرميد_تسلسل_لوجيك_بريك` | `mermaid.sequence.logic.Break` | دالة |
| `ميرميد_تسلسل_لوجيك_كريتيكال` | `mermaid.sequence.logic.Critical` | دالة |
| `ميرميد_تسلسل_لوجيك_لوب` | `mermaid.sequence.logic.Loop` | دالة |
| `ميرميد_تسلسل_لوجيك_لوجيك` | `mermaid.sequence.logic.Logic` | دالة |
| `ميرميد_تسلسل_لوجيك_وبتيونال` | `mermaid.sequence.logic.Optional` | دالة |
| `ميرميد_تسلسل_لينك_ارو_أنواع` | `mermaid.sequence.link.ArrowTypes` | دالة |
| `ميرميد_تسلسل_لينك_لينك` | `mermaid.sequence.link.Link` | دالة |
| `ميرميد_تسلسل_يليمينت_اكتور` | `mermaid.sequence.element.Actor` | دالة |
| `ميرميد_تسلسل_يليمينت_بارتيسيبانت` | `mermaid.sequence.element.Participant` | دالة |
| `ميرميد_تسلسل_يليمينت_بوكس` | `mermaid.sequence.element.Box` | دالة |
| `ميرميد_تسلسل_يليمينت_ريكت` | `mermaid.sequence.element.Rect` | دالة |
| `ميرميد_تسلسل_يليمينت_نوت` | `mermaid.sequence.element.Note` | دالة |
| `ميرميد_تسلسل_يليمينت_نوت_بوسيتيون` | `mermaid.sequence.element.NotePosition` | دالة |
| `ميرميد_جراف_جراف` | `mermaid.graph.Graph` | دالة |
| `ميرميد_جراف_جراف_ساف` | `mermaid.graph.Graph.save` | دالة |
| `ميرميد_ديريكتيون` | `mermaid.Direction` | دالة |
| `ميرميد_ريقدياجرام_ريكويريمينت_دياجرام` | `mermaid.reqdiagram.RequirementDiagram` | دالة |
| `ميرميد_ريقدياجرام_ريكويريمينت_ريسك` | `mermaid.reqdiagram.requirement.Risk` | دالة |
| `ميرميد_ريقدياجرام_ريكويريمينت_ريكويريمينت` | `mermaid.reqdiagram.requirement.Requirement` | دالة |
| `ميرميد_ريقدياجرام_ريكويريمينت_فيريفي_ميثود` | `mermaid.reqdiagram.requirement.VerifyMethod` | دالة |
| `ميرميد_ريقدياجرام_ريكويريمينت_نوع` | `mermaid.reqdiagram.requirement.Type` | دالة |
| `ميرميد_ريقدياجرام_لينك_لينك` | `mermaid.reqdiagram.link.Link` | دالة |
| `ميرميد_ريقدياجرام_يليمينت_يليمينت` | `mermaid.reqdiagram.element.Element` | دالة |
| `ميرميد_ستاتيدياجرام_أساس_أساس_ترانسيتيون` | `mermaid.statediagram.base.BaseTransition` | دالة |
| `ميرميد_ستاتيدياجرام_ترانسيتيون_اربط` | `mermaid.statediagram.transition.Join` | دالة |
| `ميرميد_ستاتيدياجرام_ترانسيتيون_ترانسيتيون` | `mermaid.statediagram.transition.Transition` | دالة |
| `ميرميد_ستاتيدياجرام_ترانسيتيون_تشويك` | `mermaid.statediagram.transition.Choice` | دالة |
| `ميرميد_ستاتيدياجرام_ترانسيتيون_فورك` | `mermaid.statediagram.transition.Fork` | دالة |
| `ميرميد_ستاتيدياجرام_حالة_بدء` | `mermaid.statediagram.state.Start` | دالة |
| `ميرميد_ستاتيدياجرام_حالة_حالة` | `mermaid.statediagram.state.State` | دالة |
| `ميرميد_ستاتيدياجرام_حالة_دياجرام` | `mermaid.statediagram.StateDiagram` | دالة |
| `ميرميد_ستاتيدياجرام_حالة_كومبوسيت` | `mermaid.statediagram.state.Composite` | دالة |
| `ميرميد_ستاتيدياجرام_حالة_كونكورينت` | `mermaid.statediagram.state.Concurrent` | دالة |
| `ميرميد_ستاتيدياجرام_حالة_نهاية` | `mermaid.statediagram.state.End` | دالة |
| `ميرميد_ستيل_ستيل` | `mermaid.style.Style` | دالة |
| `ميرميد_فلوتشارت_فلو_تشارت` | `mermaid.flowchart.FlowChart` | دالة |
| `ميرميد_فلوتشارت_لينك_لينك` | `mermaid.flowchart.link.Link` | دالة |
| `ميرميد_فلوتشارت_لينك_لينك_رأس` | `mermaid.flowchart.link.LinkHead` | دالة |
| `ميرميد_فلوتشارت_لينك_لينك_شاب` | `mermaid.flowchart.link.LinkShape` | دالة |
| `ميرميد_فلوتشارت_نود_نود` | `mermaid.flowchart.node.Node` | دالة |
| `ميرميد_فلوتشارت_نود_نود_شاب` | `mermaid.flowchart.node.NodeShape` | دالة |
| `ميرميد_كونفيجوراتيون_إعداد` | `mermaid.configuration.Config` | دالة |
| `ميرميد_كونفيجوراتيون_ثيميس` | `mermaid.configuration.Themes` | دالة |
| `ميرميد_ميندماب_ليفيل_ليفيل` | `mermaid.mindmap.level.Level` | دالة |
| `ميرميد_ميندماب_ليفيل_ليفيل_أضف_تشيلد` | `mermaid.mindmap.level.Level.add_child` | دالة |
| `ميرميد_ميندماب_ليفيل_ليفيل_شاب` | `mermaid.mindmap.level.LevelShape` | دالة |
| `ميرميد_ميندماب_ليفيل_ليفيل_قائمة_نص` | `mermaid.mindmap.level.Level.list_str` | دالة |
| `ميرميد_ميندماب_ليفيل_ليفيل_قائمة_نص_إلى_نص` | `mermaid.mindmap.level.Level.list_str_to_str` | دالة |
| `ميرميد_ميندماب_ميندماب` | `mermaid.mindmap.Mindmap` | دالة |
| `ميرميد_وتيلس_حمّل` | `mermaid.utils.load` | دالة |
| `ميرميد_وتيلس_نص_إلى_سناك_كاس` | `mermaid.utils.text_to_snake_case` | دالة |
| `ميرميد_وسيرجاورني_اكتور_اكتور` | `mermaid.userjourney.actor.Actor` | دالة |
| `ميرميد_وسيرجاورني_تاسك_تاسك` | `mermaid.userjourney.task.Task` | دالة |
| `ميرميد_وسيرجاورني_سيكتيون_سيكتيون` | `mermaid.userjourney.section.Section` | دالة |
| `ميرميد_وسيرجاورني_وسير_جاورني` | `mermaid.userjourney.UserJourney` | دالة |
| `ميرميد_يردياجرام_ER_دياجرام` | `mermaid.erdiagram.ERDiagram` | دالة |
| `ميرميد_يردياجرام_لينك_لينك` | `mermaid.erdiagram.link.Link` | دالة |
| `ميرميد_يردياجرام_ينتيتي_ينتيتي` | `mermaid.erdiagram.entity.Entity` | دالة |
| `ميرميد_يردياجرام_ينتيتي_ينتيتي_أضف_اتريبوت` | `mermaid.erdiagram.entity.Entity.add_attribute` | دالة |
| `ميرميد_يردياجرام_ينتيتي_ينتيتي_بويلد_اتريبوتيس` | `mermaid.erdiagram.entity.Entity.build_attributes` | دالة |
| `ميرميد_يردياجرام_ينتيتي_ينتيتي_حدّث_اتريبوتيس` | `mermaid.erdiagram.entity.Entity.update_attributes` | دالة |
| `ميرميد_يكون_يكون` | `mermaid.icon.Icon` | دالة |
