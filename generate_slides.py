from pptx import Presentation

def create_ppt(title, summary):

    prs = Presentation()

    slide_layout = prs.slide_layouts[1]

    slide = prs.slides.add_slide(slide_layout)

    slide.shapes.title.text = title

    slide.placeholders[1].text = summary[:500]

    prs.save(f"slides/{title}.pptx")