"""Rebuild the two worked examples with python-pptx 1.0.2."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.chart.data import CategoryChartData
from pptx.oxml.xmlchemy import OxmlElement

OUT=Path(__file__).resolve().parent
INK='162C34'
MUT='455E65'
TEAL='006856'
PALE='CAE5DA'
PAPER='F8F7F2'
FONT='Microsoft YaHei'
def rgb(c):return RGBColor.from_string(c)
def box(s,x,y,w,h,color):
    shape=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,*map(Inches,(x,y,w,h)))
    shape.fill.solid();shape.fill.fore_color.rgb=rgb(color);shape.line.fill.background()
    return shape
def label(s,x,y,w,h,text,size=20,color=INK,bold=False):
    shape=s.shapes.add_textbox(*map(Inches,(x,y,w,h)));tf=shape.text_frame
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    tf.word_wrap=True
    for i,line in enumerate(text.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        run=p.add_run();run.text=line;run.font.name=FONT;run.font.size=Pt(size);run.font.bold=bold;run.font.color.rgb=rgb(color)
        east=OxmlElement('a:ea');east.set('typeface',FONT);run._r.get_or_add_rPr().append(east)
    return shape
def deck():
    r=Presentation();r.slide_width=Inches(13.333);r.slide_height=Inches(7.5);return r
def slide(r,section,title,notes):
    s=r.slides.add_slide(r.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(PAPER)
    label(s,.72,.45,12,.4,section,15,TEAL,True);label(s,.7,1,12,.95,title,38,INK,True)
    s.notes_slide.notes_text_frame.text=notes
    return s
def array(s,y,lo,hi,mid=None,answer=None):
    for i,val in enumerate([2,4,4,7,9]):
        x=2.65+i*1.65
        box(s,x,y,1.48,.76,TEAL if i==mid or i==answer else PALE if lo<=i<hi else 'E5E6E1')
        label(s,x+.52,y+.09,.85,.56,str(val),27,'FFFFFF' if i in (mid,answer) else INK,True)
        label(s,x+.59,y+.81,.6,.38,str(i),14,MUT)
def algorithm():
    r=deck();s=slide(r,'算法课   /   有序数组','两个 4，应该返回哪个位置？','先让同学报一个下标。普通的命中检查可能停在第二个 4；这道题需要左边界。')
    label(s,.75,2.17,12,.55,'目标：第一个值 ≥ 4 的位置，下标从 0 开始。',24)
    array(s,3.12,0,5,answer=1);label(s,.75,5.35,12,.8,'下标 1 满足条件；它左边的 2 仍然小于 4。',25,TEAL,True)
    s=slide(r,'算法课   /   三次比较','相等时，把右边界移到 mid','区间约定左闭右开。小于目标时排除 mid，否则保留 mid 作为可能的答案。每次区间都缩小。')
    label(s,.78,1.81,12,.36,'区间 [lo, hi) 包含 lo，不包含 hi；mid 向下取整。',16,MUT)
    for y,left,right in [(2.18,'[0, 5)     mid = 2','a[2] = 4，令 hi = 2'),(3.40,'[0, 2)     mid = 1','a[1] = 4，令 hi = 1'),(4.62,'[0, 1)     mid = 0','a[0] = 2，令 lo = 1')]:
        box(s,.76,y,4.45,.84,PALE);label(s,1.03,y+.13,4.1,.65,left,24,INK,True)
        label(s,5.60,y+.13,6.9,.65,right,25)
    label(s,.76,6.18,12,.64,'lo = hi = 1 时停止，返回 1。',23,TEAL,True)
    s=slide(r,'算法课   /   边界','没有元素满足条件时，返回 n','不变式：lo 左侧都小于目标，hi 及其右侧的数组元素都大于等于目标。空数组直接返回 0。')
    box(s,.72,2.18,6.5,4.18,INK)
    label(s,1,2.53,6.05,3.68,'lo, hi = 0, len(a)\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    if a[mid] < target:\n        lo = mid + 1\n    else:\n        hi = mid\nreturn lo',20,'FFFFFF')
    label(s,7.72,2.65,4.9,.69,'如果查找 10 呢？',26,TEAL,True)
    label(s,7.72,3.62,4.7,2.5,'每个数都小于 10。\n最终 lo = hi = 5。\n返回 n 后，不能直接用它取值。',21)
    r.save(OUT/'workflow-algorithm.pptx')
def pilot():
    r=deck();s=slide(r,'试点复盘   /   模拟数据','新版记录平均用时少了 2.5 分钟','模拟原始耗时（分钟）：旧版 12、10、9、11、12、8、10、12，总计 84；新版 8、8、9、7、8、6、9、9，总计 64。各除以 8，均值相差 2.5 分钟。')
    data=CategoryChartData();data.categories=['旧版','新版'];data.add_series('平均耗时（分钟）',[10.5,8])
    c=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,*map(Inches,(.74,2.24,7.1,4.48)),data).chart
    c.has_legend=False;c.value_axis.minimum_scale=0;c.value_axis.maximum_scale=12;c.value_axis.major_unit=4
    c.category_axis.tick_labels.font.size=Pt(18);c.value_axis.tick_labels.font.size=Pt(14)
    c.plots[0].has_data_labels=True;c.plots[0].data_labels.position=XL_LABEL_POSITION.OUTSIDE_END;c.plots[0].data_labels.font.size=Pt(17)
    c.series[0].format.fill.solid();c.series[0].format.fill.fore_color.rgb=rgb(TEAL)
    label(s,8.32,2.6,4,.63,'两组各 8 次',26,TEAL,True);label(s,8.32,3.52,4,2.33,'任务未配对，难度未控制。\n还不能把差距归因于版本。',20)
    s=slide(r,'试点复盘   /   质量','新版的 8 次记录里，有 2 次返工','两组都很小，多一次返工不足以断定质量变差。两组数据同页给出，便于核对。')
    label(s,.8,2.44,2.2,.6,'旧版',23,MUT,True);label(s,.8,3.63,2.2,.6,'新版',23,MUT,True)
    for y,k in [(2.45,1),(3.65,2)]:
        for i in range(8):box(s,3+i*.77,y,.58,.58,'A8492D' if i<k else 'C7D6D0')
        label(s,9.5,y-.05,2.8,.8,f'{k} / 8 返工',25,INK,True)
    label(s,.8,5.42,11.8,.88,'每个方块代表一次任务；深橙表示需要返工。',20,MUT)
    s=slide(r,'试点复盘   /   决策','先做配对复测，再决定是否推广','建议而非已定计划。复测时保留每个任务的原始记录，检查时间收益是否以返工为代价。')
    for y,title,body in [(2.17,'选同一批任务','让旧版和新版分别完成相同任务，控制任务差异。'),(3.56,'同时记录两项结果','每个任务各记耗时与是否返工，保留逐项对照。'),(4.95,'带着配对结果回来','核对耗时改善是否稳定，以及返工是否增加，再定推广范围。')]:
        label(s,.78,y,4.0,.82,title,25,TEAL,True);label(s,5.02,y,7.2,1.12,body,21)
    r.save(OUT/'workflow-pilot.pptx')
if __name__=='__main__':algorithm();pilot()
