# Page bodies (executed inside build.py). Each section is wrapped in a Component comment.

# ======================================================================== ABOUT
def about():
    m = []
    m.append(page_hero('Web assets/Images/About/team-hero.jpeg', 'Who We Are', width='about', content='md',
        pos='0 -87px', picture_tablet='Web assets/Images/About/leadership-team.png',
        text='At Willamette Carpentry, craftsmanship is more than a profession—it’s a lifelong passion. Founded by Serge Durshepk, a dedicated artisan whose journey with wood began in elementary school with an Oregon Trail wagon project and blossomed into award-winning sailboat creation in middle school. While attending Portland State University, he started working as an apprentice under a master carpenter. This passion for details and craftsmanship led Serge to launch Willamette Carpentry in 2003 and build a company that embodies the love for transforming spaces with custom woodwork. Now, 21 years later, we are proud to bring exceptional craftsmanship and innovative designs to homes and spaces across the Portland Metro area. Experience the artistry and dedication that set us apart in every project we undertake.',
                extra='\n      <a class="text-btn text-btn--light" href="careers.html">Join Our Team</a>'))

    words = '\n'.join('    <span class="word-strip__word">WILLAMETTE</span>' for _ in range(4))
    m.append(comp('AboutMission', ind(f'''<section class="mission" aria-labelledby="mission-title" data-theme="dark" data-anim="fade-in">
{comp("WordStrip", f'  <div class="word-strip" aria-hidden="true">{chr(10)}{words}{chr(10)}  </div>', "  ")}  <div class="mission__content">
    <h2 class="t-h2" id="mission-title">Our Mission</h2>
    <p class="t-body">At Willamette Carpentry, our mission is to transform spaces through exceptional craftsmanship and innovative design. We bring unparalleled craftsmanship to life in every detail, from grand designs to intricate features. By fostering a culture of collaboration, skill development, and relentless attention to quality, we turn ordinary spaces into extraordinary showcases of artistry. Our unwavering pursuit of perfection and client satisfaction drives us to set new standards of excellence, inspiring our team and creating lasting impressions through our custom carpentry solutions.</p>
  </div>
</section>''', 4)))

    faq = accordion('faq', [
        ('What materials do you commonly use in your carpentry?', ps('In finish carpentry, we will work with any wood species that a customer wants… Very commonly used wood species are: Alder, Oak, Red Fir, Hemlock, Poplar, Maple, and Walnut.')),
        ('Do you offer any additional services (e.g., installation, design consultation)?', ps('YES. Absolutely. We do everything from design to complete fabrication and installation. We can take any concept and turn it into life! We can also take on any size remodel as Willamette Carpentry is a licensed and bonded general contractor.')),
    ])
    m.append(media_text('what', 'What Does Willamette Carpentry DO?',
        '<div class="media-text__text t-body">\n  <p>Willamette Carpentry specializes in finish carpentry, offering a wide range of services including interior trim, custom woodwork, beams, stairs, wall paneling, and more. From general carpentry tasks like doors and trim to complete home remodels and updates, we bring your vision to life. We collaborate closely with homeowners and designers to create dream spaces that reflect your unique style and needs.</p>\n</div>\n' + faq,
        media([('Web assets/Images/Shared/staircase-chandelier.jpg', 'Curved staircase with wrought-iron balusters and chandelier', ''),
               ('Web assets/Images/Shared/staircase-railing.jpg', 'Staircase with sculpted metal railing and pendant lights', '')]),
        inset='start', fixed_light=False))

    quality = accordion('quality', [
        ('Skilled Craftsmanship', ps('Our team consists of highly skilled artisans who are dedicated to their craft and continuously hone their skills')),
        ('Premium Materials', ps('We use only the finest materials to guarantee durability and aesthetic appeal.')),
        ('Attention to Detail', ps('We pay close attention to every detail, from initial design to final installation, ensuring flawless execution.')),
        ('Collaboration and Communication', ps('We work closely with homeowners and designers, maintaining open communication to ensure the final product meets your vision and standards.')),
        ('Quality Control', ps('Rigorous quality checks are conducted at every stage of the project to maintain our high standards and ensure that every piece is perfect.')),
    ])
    m.append(media_text('quality', 'Craftsmanship and Quality',
        '<div class="media-text__text t-body">\n  <p>At Willamette Carpentry, our attention to detail sets us apart. Our passion for our craft drives us to exceed your expectations with every project. We take pride in our meticulous approach, ensuring that every aspect of our work reflects our commitment to excellence and your satisfaction.</p>\n</div>\n'
        '<div class="media-text__text t-body">\n  <p><strong>At Willamette Carpentry, we ensure the quality of our products through a meticulous process that emphasizes precision and excellence. Our approach includes:</strong></p>\n</div>\n' + quality,
        media([('Web assets/Images/About/craft-exterior.jpg', 'White exterior with paneled bay windows', ''),
               ('Web assets/Images/About/craft-shelving.jpg', 'Built-in floating shelves', '')]),
        media_first=True, inset='start', fixed_light=False))

    sig = comp('OwnerSignature', f'''<div class="signature">
  {img("Web assets/Images/About/serge-signature.png", "Serge Durshpek signature", "signature__img")}
  <h3 class="t-label signature__name">Serge Durshpek,</h3>
  <p class="signature__role">Owner</p>
</div>''', '')
    m.append(media_text('owner', 'Meet the Owner',
        '<div class="media-text__text media-text__text--owner t-body">\n'
        '  <p>As a student attending Portland State University 20 years ago, owner Serge Durshpek discovered his love for carpentry and he hasn’t looked back since. Working with his hands and expressing his creativity through carpentry captivated Serge, from conceptualizing an idea to designing it to stepping back and seeing the finished product.</p>\n'
        '  <p>Upon graduating from PSU, Serge started Willamette Carpentry with a simple business philosophy: never cut corners, do it right the first time, and always follow through. His commitment to excellence has seen the company grow from one man to a team of dedicated, high-end finish carpenters. Serge’s ethics of integrity, character, communication, transparency, and teamwork are the same non-negotiable standards the company follows today.<br><br>Outside of his role overseeing teams and projects at Willamette Carpentry, Serge invests his time working with local nonprofits in Vancouver, as well as volunteering internationally. Serge and his wife Alina live in Washington with their four kids and enjoy spending every minute they can together.</p>\n'
        '</div>\n' + sig,
        media([('Web assets/Images/About/serge-owner.jpg', 'Serge Durshpek, owner of Willamette Carpentry', 'media-text__img--tall')]),
        inset='end', fixed_light=False))

    counters = [('', '30', '+', 'Team Members'), ('#', '5', '', 'Top Carpentry Contractor in the PNW'), ('', '25', '+', 'Years in Business'), ('', '10', '+', 'Cities Covered'), ('', '83', '%', 'Repeat Customers')]
    cs = '\n'.join(f'''    <div class="counter">
      <p class="t-h2 counter__value"><span class="counter__prefix">{p}</span><span>{n}</span><span class="counter__suffix">{s}</span></p>
      <p class="t-label">{e(t)}</p>
    </div>''' for p, n, s, t in counters)
    m.append(comp('CounterStrip', ind(f'''<section class="counter-strip" aria-label="Company highlights" data-theme="light" data-anim="fade-in">
  <div class="counter-strip__row">
{cs}
  </div>
</section>''', 4)))

    lw = '\n'.join('    <span class="word-strip__word">Willamette Leadership Team</span>' for _ in range(2))
    m.append(comp('LeadershipBanner', ind(f'''<section class="leadership" aria-label="Willamette Leadership Team" data-theme="dark">
{comp("WordStrip", f'  <div class="word-strip" aria-hidden="true">{chr(10)}{lw}{chr(10)}  </div>', "  ")}  {img("Web assets/Images/About/leadership-team.png", "The Willamette Carpentry leadership team", "leadership__img")}
</section>''', 4)))

    def card(p):
        return f'''<article class="member">
  <div class="member__photo">
    {img("Web assets/Images/Team/" + p["bw"], p["name"], "member__img", extra=f' style="--pos: {p["pos"]}"')}
    {img("Web assets/Images/Team/" + p["color"], "", "member__img member__img--color", extra=f' style="--pos: {p["colorPos"]}"')}
  </div>
  <div class="member__caption">
    <h3 class="t-h4">{e(p["name"])}</h3>
    <p class="t-body member__role">{e(p["role"])}</p>
  </div>
</article>'''
    rows = TEAM['rows']
    m.append(comp('TeamGrid', ind(f'''<section class="team" aria-labelledby="team-title" data-theme="dark" data-anim="fade-in">
  <div class="team__inner">
    <h2 class="t-h2" id="team-title">Meet The Team</h2>
    <div class="team__grid">
{ind(chr(10).join(card(p) for p in rows[0]), 6)}
    </div>
    <div class="team__grid team__grid--three">
{ind(chr(10).join(card(p) for p in rows[1]), 6)}
    </div>
  </div>
</section>''', 4)))

    steps = [
        ('Initial Consultation', ['We begin with an in-depth consultation to understand your vision, needs, and preferences.', 'We discuss your ideas, budget, and timeline to ensure we’re aligned from the outset.']),
        ('Design and Planning', ['Our team collaborates with you and, if applicable, your designer to create detailed plans and designs.', 'We provide expert recommendations and options to help refine your vision.']),
        ('Material Selection', ['We guide you in choosing the highest quality materials that fit your design and budget.', 'Samples and mock-ups are provided to help visualize the final product.']),
        ('Proposal and Agreement', ['A comprehensive proposal is presented, outlining the scope of work, materials, costs, and timeline.', 'Once approved, a formal agreement is signed to kick off the project.']),
        ('Construction and Craftsmanship', ['Our skilled craftsmen begin the construction process, maintaining open communication throughout.', 'Regular updates and site visits ensure you’re informed and involved at every stage.']),
        ('Quality Control', ['We perform rigorous quality checks throughout the project to ensure adherence to our high standards.', 'Any issues are promptly addressed to maintain the integrity of the work']),
        ('Final Walkthrough and Completion', ['Upon completion, we conduct a detailed walkthrough with you to ensure every aspect meets your expectations.', 'Any final adjustments are made to guarantee your complete satisfaction.']),
        ('Post-Project Support', ['We offer continued support and are available for any future needs or additional projects.', 'Our relationship with clients extends beyond project completion, ensuring long-term satisfaction and trust.']),
    ]
    acc = accordion('process', [(t, '<ul>\n' + '\n'.join(f'  <li>{e(x)}</li>' for x in li) + '\n</ul>') for t, li in steps])
    m.append(comp('ProcessSection', ind(f'''<section class="process" aria-labelledby="process-title" data-theme="light">
  <div class="process__inner">
    <h2 class="t-h2" id="process-title">Customer Experience</h2>
    <p class="t-body">At Willamette Carpentry, we prioritize a collaborative and transparent process to ensure a seamless experience for our clients from start to finish. Here’s how we work with you:</p>
{ind(acc, 4)}
    <p class="t-body">This structured and client-focused approach ensures a smooth, enjoyable experience and a final product that surpasses your expectations.</p>
  </div>
</section>''', 4)))

    def bp(items):
        return '\n'.join(f'<p><b>{e(a)}:</b> {e(b)}</p>' for a, b in items)
    core = accordion('core-values', [
        ('Humility', bp([('Open Communication', 'Encourage open dialogue where team members feel comfortable sharing ideas and feedback.'), ('Recognition of Others', 'Regularly acknowledge and celebrate the contributions and achievements of all team members.'), ('Continuous Learning', 'Promote a culture of learning where team members seek knowledge and improvement without arrogance')])),
        ('Dependable', bp([('Reliable Processes', 'Establish and follow consistent processes for project management and client communication.'), ('Accountability', 'Hold team members accountable for their responsibilities and deliverables.'), ('Client Trust', 'Build trust with clients through timely updates, meeting deadlines, and delivering quality work.')])),
        ('Positive Mindset', bp([('Encouragement', 'Foster an environment where positivity is encouraged, and setbacks are seen as opportunities for growth.'), ('Supportive Culture', 'Provide support and resources for team members to maintain a positive attitude, such as mental health days or team-building activities.'), ('Problem-Solving', 'Approach challenges with a solution-oriented mindset, focusing on how to overcome obstacles constructively.')])),
    ], open_first=True)
    m.append(media_text('core', 'Company Core Values', core,
        media([('Web assets/Images/About/values-ceiling.jpg', 'Coffered ceiling detail', ''),
               ('Web assets/Images/About/values-molding.jpg', 'Exterior trim and molding detail', '')]),
        media_first=True, inset='start', fixed_light=False))

    member = accordion('member-values', [
        ('Efficient', bp([('Training', 'Provide training and tools to improve productivity and efficiency.'), ('Streamlined Processes', 'Implement and continuously refine processes to reduce waste and enhance efficiency.'), ('Time Management', 'Encourage effective time management practices and set clear priorities.')])),
        ('Teamwork', bp([('Collaborative Projects', 'Promote collaborative projects that require team members to work together towards common goals.'), ('Team Meetings', 'Hold regular team meetings to discuss progress, challenges, and collective solutions.'), ('Inclusive Environment', 'Create an inclusive environment where every team member feels valued and heard.')])),
        ('Coachability', bp([('Feedback Culture', 'Establish a feedback culture where constructive feedback is given and received positively.'), ('Mentorship Programs', 'Implement mentorship programs where experienced team members coach and guide newer employees.'), ('Professional Development', 'Offer opportunities for professional development and continuous learning.')])),
        ('Punctuality', bp([('Set Expectations', 'Clearly communicate the importance of punctuality and set expectations for meeting deadlines and attendance.'), ('Lead by Example', 'Encourage leaders and managers to model punctual behavior.'), ('Reward Systems', 'Implement reward systems for punctuality and reliability.')])),
        ('Consistency', bp([('Standard Operating Procedures', 'Develop and maintain standard operating procedures to ensure consistency in work quality and processes.'), ('Regular Reviews', 'Conduct regular reviews of work and processes to ensure consistency is maintained.'), ('Performance Metrics', 'Use performance metrics to track and promote consistency.')])),
        ('Willingness to Serve Anywhere', bp([('Flexibility', 'Foster a flexible work environment where team members are open to taking on different roles and responsibilities.'), ('Cross-Training', 'Provide cross-training opportunities to equip team members with diverse skills.'), ('Supportive Leadership', 'Ensure leaders support and encourage team members to step out of their comfort zones and serve where needed.')])),
    ])
    m.append(media_text('member', 'Team Member Values',
        '<div class="media-text__text t-body">\n  <p>By embedding these core and team member values into everyday operations, Willamette Carpentry can create a positive, efficient, and cohesive work environment that drives excellence and client satisfaction.</p>\n</div>\n' + member,
        media([('Web assets/Images/About/team-fun.jpg', 'The Willamette Carpentry team having fun', 'media-text__img--short-mobile')]),
        inset='start', fixed_light=False))

    m.append(comp('TestimonialsSection', ind(f'''<section class="testimonials-section" aria-label="Client testimonials" data-theme="light" data-anim="fade-in">
  <div class="container container--narrow testimonials-section__inner">
{ind(quotes_simple(), 4)}
  </div>
</section>''', 4)))

    page('about.html', 'about', *META['about'],
         ['PageHero', 'WordStrip', 'AboutMission', 'MediaText', 'Accordion', 'OwnerSignature', 'CounterStrip',
          'LeadershipBanner', 'TeamGrid', 'ProcessSection', 'TestimonialsSection', 'TestimonialSlider'],
         '\n'.join(m), ['quotes'])

# ======================================================================== PORTFOLIO
def portfolio():
    m = [page_hero('Web assets/Images/Portfolio/portfolio-hero.webp', 'Services Portfolio', pos='0 -422px', mod='page-hero--portfolio',
        text='Curious about the work we’ve done? Take a glimpse into our portfolio to see examples of our past projects. From elegant trim work to intricate carpentry, our portfolio showcases the craftsmanship and attention to detail that sets Willamette Carpentry apart.',
        text_cls='page-hero__text--short')]
    filt = []
    for c in PORT['categories']:
        if c['slug'] == '__all':
            filt.append(f'<a class="portfolio__filter-item" href="portfolio.html" aria-current="page">{e(c["label"])}</a>')
        else:
            href = {'staircase': 'services-staircase.html', 'beams': 'services-beams-ceilings.html'}.get(c['slug'], f'services-{c["slug"]}.html')
            filt.append(f'<a class="portfolio__filter-item" href="{ea(href)}">{e(c["label"])}</a>')
    cards = '\n'.join(f'''<a class="project-card" href="{p["href"]}">
  {img(p["image"], "", "project-card__img")}
  <h3 class="t-h3">{e(p["title"])}</h3>
</a>''' for p in PORT['projects'])
    m.append(comp('PortfolioGrid', ind(f'''<section class="surface-light portfolio" aria-labelledby="portfolio-title" data-theme="light">
  <div class="container portfolio__inner">
    <h2 class="t-h2" id="portfolio-title" data-anim="fade-in-left">Explore Our Portfolio</h2>
    <!-- Live filter swaps the grid for an AJAX-loaded per-category gallery (not converted).
         "All" is this page; each category links to its service page, which carries that category's gallery. -->
    <nav class="portfolio__filter" aria-label="Portfolio categories" data-anim="fade-in">
{ind(chr(10).join(filt), 6)}
    </nav>
    <div class="portfolio__grid">
{ind(cards, 6)}
    </div>
  </div>
</section>''', 4)))
    page('portfolio.html', 'portfolio', *META['portfolio-services'], ['PageHero', 'PortfolioGrid', 'ProjectCard'], '\n'.join(m), [])

# ======================================================================== TESTIMONIALS
def testimonials():
    m = [page_hero('Web assets/Images/Testimonials/testimonials-hero.jpg', 'Testimonials', width='narrow', content='lg')]
    m.append(comp('TestimonialsIntro', ind(f'''<section class="surface-light testimonials-intro" aria-labelledby="intro-title" data-theme="light">
  <div class="container container--narrow testimonials-intro__inner">
    <div class="testimonials-intro__head">
      <h2 class="t-h2 testimonials-intro__title" id="intro-title" data-anim="fade-in-left">Our Client Testimonials</h2>
      <p class="t-body testimonials-intro__text">There’s a reason we’ve built a reputation for high skill, high-impact, on-time-on-dollar results on complex, demanding projects. We adapt to change without sacrificing the quality your customers demand.</p>
      <a class="text-btn" href="https://g.page/r/Cd8Uenxc465HEAI/review">Leave Us a Review</a>
    </div>
{ind(quotes_featured(), 4)}
  </div>
</section>''', 4)))
    m.append(comp('CtaBand', ind(f'''<section class="cta-band" aria-labelledby="cta-title">
  <div class="cta-band__inner">
    <div class="cta-band__content">
      <h2 class="t-h2" id="cta-title">Get in Touch</h2>
      <p class="t-body cta-band__text">Ready to start building the home of your dreams? Don’t hesitate to reach out to us with any questions or to schedule a consultation. Our friendly and knowledgeable team is here to assist you every step of the way. Let’s embark on this exciting journey together and turn your vision into reality.</p>
    </div>
    <div class="cta-band__action">
      <a class="cta-band__button t-label" href="contact.html">Get In touch {icon("icon-arrow-right.svg")}</a>
    </div>
  </div>
</section>''', 4)))
    page('testimonials.html', 'testimonials', *META['testimonials'],
         ['PageHero', 'TestimonialsIntro', 'TestimonialSlider', 'CtaBand'], '\n'.join(m), ['quotes'])

# ======================================================================== CAREERS
def field(fid, name, ph, typ='text', full=False, req=False, label=None, extra=''):
    fc = ' light-form__field--full' if full else ''
    r = ' required' if req else ''
    lab = label or ph
    if typ == 'textarea':
        ctl = f'<textarea class="light-form__input" id="{fid}" name="{name}" rows="4" placeholder="{ea(ph)}"{r}></textarea>'
    else:
        ctl = f'<input class="light-form__input" type="{typ}" id="{fid}" name="{name}" placeholder="{ea(ph)}"{r}{extra}>'
    return f'''<div class="light-form__field{fc}">
  <label class="visually-hidden" for="{fid}">{e(lab)}</label>
  {ctl}
</div>'''

PHONE = ' pattern="[0-9()#&amp;+*\\-=.]+" title="Only numbers and phone characters (#, -, *, etc) are accepted."'

def careers():
    m = [page_hero('Web assets/Images/Careers/careers-hero.jpg', 'Career', width='narrow', content='lg')]
    fields = '\n'.join([
        field('career-firstname', 'firstname', 'First Name'),
        field('career-lastname', 'lastname', 'Last Name'),
        field('career-email', 'email', 'Email', 'email', req=True),
        field('career-phone', 'phone', 'Phone', 'tel', extra=PHONE),
        field('career-experience', 'experience', 'Years of experience', full=True, label='Experience'),
        field('career-employer', 'last_employer', 'Last employer worked for', label='Last employer'),
        field('career-duration', 'duration', 'Duration'),
        field('career-message', 'message', 'Message', 'textarea', full=True),
    ])
    form = comp('LightForm', f'''<!-- Form submission is NOT connected (live site posts to Elementor Pro + reCAPTCHA v3). -->
<form class="light-form" action="#" method="post">
{ind(fields, 2)}
  <button class="light-form__submit t-label" type="submit">{icon("icon-paper-plane.svg")}<span>Send</span></button>
</form>''', '')
    m.append(comp('FormSplit', ind(f'''<section class="surface-light form-split" aria-labelledby="join-title" data-theme="light" data-anim="fade-in">
  <div class="form-split__grid">
    <div class="form-split__intro">
      <h2 class="t-h2" id="join-title">Join Our Team!</h2>
      <p class="t-body">Be part of a team committed to excellence and innovation. At Willamette Carpentry, we value dedication, collaboration, and craftsmanship. Whether you’re an experienced professional or eager to grow your skills, we offer opportunities to contribute to impactful projects and advance your career. Join us in shaping exceptional results and building a strong future together.</p>
    </div>
    <div class="form-split__form">
{ind(form, 6)}
    </div>
  </div>
</section>''', 4)))
    feats = [('icon-pay-benefits.svg', 'Competitive Pay &amp; Benefits', 'At Willamette Carpentry, we prioritize your well-being by providing competitive salaries and comprehensive benefits. Our offerings include paid time off, ensuring you have the support you need for a balanced life.'),
             ('icon-skill-development.svg', 'Skill Development', 'At Willamette Carpentry, we prioritize your professional growth through continuous training and development opportunities. Join our team to enhance your skills and advance your career in a supportive environment.'),
             ('icon-team-culture.svg', 'Team Culture', 'Join a supportive team that values collaboration, respect, and innovation. We celebrate each other\'s successes and work together to achieve our goals.')]
    arts = '\n'.join(f'''<article class="feature">
  {icon(i, "feature__icon")}
  <h3 class="t-h4 feature__title">{t}</h3>
  <p class="feature__text">{x}</p>
</article>''' for i, t, x in feats)
    m.append(comp('Features', ind(f'''<section class="features" aria-labelledby="features-title" data-theme="light" data-anim="fade-in-up">
  <div class="container features__inner">
    <h2 class="t-h2" id="features-title">Why Work with Us?</h2>
    <div class="features__grid">
{ind(arts, 6)}
    </div>
  </div>
</section>''', 4)))
    m.append(media_text('working', 'Working With Us at Willamette Carpentry',
        '<p class="t-body">At Willamette Carpentry, we prioritize quality craftsmanship and client satisfaction. Our experienced team is dedicated to bringing your vision to life, whether through custom cabinetry, renovations, or new construction. We work closely with you to ensure every detail aligns with your needs and style. Experience the difference between personalized service and exceptional results with Willamette Carpentry.</p>',
        media([('Web assets/Images/Careers/working-with-us.jpg', 'Custom built-in cabinetry by Willamette Carpentry', '')]),
        title_cls='media-text__title--narrow', anim='fade-in-left', media_top=True))
    page('careers.html', 'careers', *META['career'], ['PageHero', 'FormSplit', 'LightForm', 'Features', 'MediaText'], '\n'.join(m), [])

# ======================================================================== CONTACT
def contact():
    m = [page_hero('Web assets/Images/Contact/contact-hero.jpg', 'Contact', width='narrow', content='lg', pos='50% 0%',
        text='We Work in These Major Cities: Portland, OR | Vancouver, WA | Lake Oswego, OR | Camas, WA | Beaverton, OR | Wilsonville, OR | Oregon City, OR | Tigard, OR')]
    m.append(comp('ContactIntro', ind(f'''<section class="surface-light contact-intro" aria-labelledby="chat-title" data-theme="light">
  <div class="contact-intro__inner">
    <div class="contact-intro__main">
      <h2 class="t-h2" id="chat-title" data-anim="fade-in-left">Let’s Chat</h2>
      <div class="contact-intro__lists">
        <ul class="icon-list t-label">
          <li>{icon("icon-phone.svg")}<a href="tel:971-500-0996">971-500-0996</a></li>
          <li>{icon("icon-envelope.svg")}<a href="mailto:office@willamettecarpentry.com">office@willamettecarpentry.com</a></li>
        </ul>
        <ul class="icon-list t-label">
          <li>{icon("icon-calendar.svg")}<span>Monday-Friday</span></li>
          <li>{icon("icon-clock.svg")}<span>8:30am to 4:00pm</span></li>
        </ul>
      </div>
    </div>
    <p class="t-body contact-intro__text">Ready to transform your space with Willamette finish carpentry? Don’t wait any longer –<a href="#project-title"> contact us today</a> to schedule a consultation with our team. Let us bring your vision to life with precision, passion, and unparalleled expertise. Experience the Willamette Carpentry difference for yourself!</p>
  </div>
</section>''', 4)))
    budget = ['Under $10,000', '$10,000 – $50,000', '$50,000 – $100,000', '$100,000 – $250,000', 'Over $250,000']
    hear = ['Google', 'Instagram', 'Facebook', 'Pinterest', 'Houzz', 'Friend/Family', 'Saw Your Work', 'Truck/Job Site Sign', 'Home Show/Event', 'Other']
    types = ['Staircase', 'Barn Doors', 'Benches &amp; Built-ins', 'Custom Woodwork', 'Pivot Doors', 'Secret Doors', 'Crown', 'Door Install', 'Closet Shelving', 'Wall Paneling', 'Mantels &amp; Fireplace', 'Beams &amp; Ceilings']
    def select(fid, name, first, opts):
        o = '\n'.join(f'      <option>{e(x)}</option>' for x in opts)
        return f'''<div class="light-form__field light-form__field--full">
  <label class="visually-hidden" for="{fid}">{e(first.strip())}</label>
  <div class="light-form__select">
    <select class="light-form__input" id="{fid}" name="{name}">
      <option value="">{e(first)}</option>
{o}
    </select>
  </div>
</div>'''
    checks = '\n'.join(f'    <label class="light-form__check"><input type="checkbox" name="project_type[]" value="{t}"> {t}</label>' for t in types)
    fields = '\n'.join([
        field('contact-fullname', 'fullname', 'Full Name', full=True, req=True),
        field('contact-email', 'email', 'Email', 'email', req=True),
        field('contact-phone', 'phone', 'Phone', 'tel', req=True, extra=PHONE),
        select('contact-budget', 'estimated_budget', 'Estimated Budget', budget),
        f'''<fieldset class="light-form__field light-form__field--full light-form__checks">
  <legend class="light-form__legend">Type Of Project</legend>
{checks}
</fieldset>''',
        field('contact-start', 'start_date', 'Estimated Project Start Date', full=True),
        select('contact-hear', 'hear_about_us', 'How Did You Hear About Us?', hear),
        field('contact-message', 'message', 'Tell us a bit more about your project.', 'textarea', full=True),
        '''<div class="light-form__field light-form__field--full">
  <label class="light-form__check light-form__check--note"><input type="checkbox" name="consent" value="yes"> By submitting this form, you agree to be contacted by our team. Your information will be handled with care in accordance with our privacy standards &amp; data policies.</label>
</div>''',
    ])
    form = comp('LightForm', f'''<!-- Form submission is NOT connected (live site posts to Elementor Pro + reCAPTCHA v3). -->
<form class="light-form light-form--soft" action="#" method="post">
{ind(fields, 2)}
  <button class="light-form__submit light-form__submit--spaced t-label" type="submit">{icon("icon-paper-plane.svg")}<span>Send</span></button>
</form>''', '')
    m.append(comp('FormSplit', ind(f'''<section class="surface-light form-split form-split--spaced" aria-labelledby="project-title" data-theme="light" data-anim="fade-in">
  <div class="form-split__grid form-split__grid--top">
    <iframe class="form-split__map" src="https://maps.google.com/maps?q=Willamette%20Carpentry%20INC%2C%201411%20Broadway%20St%2C%20Vancouver%2C%20WA%2098663%2C%20United%20States&amp;t=m&amp;z=10&amp;output=embed&amp;iwloc=near" title="Willamette Carpentry INC, 1411 Broadway St, Vancouver, WA 98663" loading="lazy"></iframe>
    <div class="form-split__form">
      <h2 class="t-h2" id="project-title">Start Your Project Today</h2>
{ind(form, 6)}
    </div>
  </div>
</section>''', 4)))
    page('contact.html', 'contact', *META['contact-us'], ['PageHero', 'ContactIntro', 'FormSplit', 'LightForm'], '\n'.join(m), [])

# ======================================================================== SERVICES › STAIRCASE
def staircase():
    m = [page_hero('Web assets/Images/Services/Staircase/staircase-hero.jpg', 'Staircase Design &amp; Installation |Vancouver, WA', content='md',
        text='Staircase Vancouver, WA: Elevate your space with the perfect combination of functionality and elegance through custom staircase solutions from Willamette Carpentry. Serving Vancouver, WA, our expert team designs and builds staircases that not only enhance your home but also reflect your personal style.')]
    m.append(media_text('transform', 'Transform Your Space with Stunning Staircases Vancouver, WA',
        '<div class="media-text__text media-text__text--last t-body">\n'
        '  <p>Searching for a stunning staircase that blends elegance with functionality? Willamette Carpentry is your go-to expert for <a href="services-staircase.html">custom staircases Vancouver, WA</a>. We craft designs tailored to match the unique style and needs of your home or office. A thoughtfully designed staircase isn’t just a functional element—it’s a focal point that elevates the beauty and value of your property. Whether your vision leans toward modern sophistication or timeless charm, our team ensures every staircase we build meets top-tier safety and aesthetic standards.</p>\n'
        '  <p>Let us bring your staircase dreams to life in Vancouver, WA!</p>\n</div>',
        media([('Web assets/Images/Services/Staircase/staircase-transform.jpg', 'Staircase Vancouver, WA', 'media-text__img--bottom')]),
        title_cls='media-text__title--narrow', anim='fade-in-left', media_top=True))
    m.append(media_text('why', 'Why Choose Willamette Carpentry for Your Staircase Needs?',
        '<div class="media-text__text media-text__text--last t-body">\n'
        '  <p><a href="index.html">Willamette Carpentry</a> is your trusted partner for staircase craftsmanship, delivering exceptional quality and attention to detail to ensure every staircase meets the highest standards of design and functionality. Our custom solutions are carefully designed to fit the unique needs of your space, combining aesthetic appeal with practicality to create a staircase that enhances your home or business. From the initial design consultation to the final installation, our team is dedicated to providing professional, transparent service, keeping you informed every step of the way. With a commitment to excellence and durability, Willamette Carpentry creates staircases that are built to last and elevate any space. If you’re searching for <strong>custom staircase installation services near me</strong>, look no further than Willamette Carpentry for quality you can trust.</p>\n</div>',
        media([('Web assets/Images/Services/Staircase/staircase-why.jpg', 'Staircase Vancouver, WA', '')]),
        media_first=True, title_cls='media-text__title--narrow', anim='fade-in-left', media_top=True))
    comps = accordion('components', [
        ('Safety and Compliance', ps('Ensuring the safety of our staircase designs is paramount. All our components comply with local building codes and regulations, guaranteeing not only aesthetics but also the safety of all users. We focus on robust construction techniques that stand the test of time.')),
        ('Sustainability Practices', ps('At Willamette Carpentry, sustainability is key to our operations. We source eco-friendly materials and employ sustainable practices throughout our manufacturing process to minimize environmental impact.')),
        ('Consultation and Support', ps('Starting with a free consultation, our team works closely with you to assess your needs and provide detailed guidance and support throughout the design and installation process. We’re here to answer any questions and make sure your project runs smoothly from start to finish.')),
    ], open_first=True)
    m.append(media_text('components', 'Staircase Components at Willamette Carpentry', comps,
        media([('Web assets/Images/Shared/staircase-chandelier.jpg', 'Curved staircase with wrought-iron balusters and chandelier', ''),
               ('Web assets/Images/Shared/staircase-railing.jpg', 'Staircase with sculpted metal railing and pendant lights', '')]),
        inset='start'))
    cards = [('Project Management and Oversight', 'Every staircase project at <a href="index.html">Willamette Carpentry</a> is overseen by experienced project managers who ensure all aspects align with client expectations and industry standards. Our hands-on approach guarantees that your staircase will be completed on time and within budget, with impeccable attention to detail.'),
             ('Maintenance and Aftercare', 'We provide comprehensive maintenance guidelines and aftercare services to ensure your staircase remains in perfect condition. Our support extends beyond installation, offering maintenance tips and periodic check-ups to help extend the lifespan of your staircase.'),
             ('Engage with Us', 'Stay connected with us through our social media channels, or subscribe to our newsletter for the latest updates, offers, and insights from the world of custom carpentry. Join our community of homeowners, architects, and designers who trust Willamette Carpentry for their carpentry needs.')]
    cl = '\n'.join(f'''<article class="info-card">
  <h3 class="t-h3">{t}</h3>
  <p class="t-body">{x}</p>
</article>''' for t, x in cards)
    m.append(comp('StickyCards', ind(f'''<section class="surface-light sticky-cards" aria-labelledby="finalizing-title" data-theme="light" data-anim="fade-in">
  <div class="sticky-cards__inner">
    <div class="sticky-cards__aside">
      <h2 class="t-h2 sticky-cards__title" id="finalizing-title">Finalizing Your Staircase Project with Willamette Carpentry</h2>
    </div>
    <div class="sticky-cards__list">
{ind(cl, 6)}
    </div>
  </div>
</section>''', 4)))
    items = '\n'.join(f'<a class="gallery__item" href="{url(g["image"])}">{img(g["image"], "Staircase project by Willamette Carpentry", "gallery__img")}</a>' for g in SVC['galleries']['staircase'])
    m.append(comp('Gallery', ind(f'''<section class="surface-light gallery" aria-labelledby="gallery-title" data-theme="light">
  <div class="container gallery__inner">
    <h2 class="t-h2" id="gallery-title" data-anim="fade-in-left">Staircase Portfolio</h2>
    <!-- Live tiles open an Elementor lightbox (not converted); here they link to the full image. -->
    <div class="gallery__grid">
{ind(items, 6)}
    </div>
  </div>
</section>''', 4)))
    m.append(other_services())
    m.append(comp('CtaPanel', ind(f'''<section class="surface-light cta-panel" aria-labelledby="cta-panel-title" data-theme="light">
  <div class="container">
    <div class="cta-panel__box">
      {img("Web assets/Images/Services/Staircase/staircase-cta.jpg", "", "cta-panel__img")}
      <h2 class="t-h2" id="cta-panel-title" data-anim="fade-in-up"><strong> Let's Build Something Beautiful Together </strong></h2>
      <p class="t-body cta-panel__text">Your dream staircase is just a conversation away. By reaching out to us, you can share your unique vision, and we’ll work together to make it a reality. At Willamette Carpentry, we pride ourselves on our precision and passion for craftsmanship. Let us transform your ideas into a stunning staircase that enhances your home’s beauty and functionality.</p>
      <a class="cta-panel__button t-label" href="contact.html">CONTACT US TODAY</a>
    </div>
  </div>
</section>''', 4)))
    page('services-staircase.html', 'services-staircase.html', *META['services_staircase-components'],
         ['PageHero', 'MediaText', 'Accordion', 'StickyCards', 'Gallery', 'ServiceCards', 'CtaPanel'], '\n'.join(m), [])

# ======================================================================== HOME (refactor of the original index.html)
def home():
    src = open(os.path.join(SCRATCH, 'index.renamed.html'), encoding='utf-8').read()
    main = src[src.index('<main id="content">') + len('<main id="content">'):src.index('</main>')]
    pre = src[src.index('  <div class="preloader"'):src.index('  <a class="skip-link"')]
    social = src[src.index('  <aside class="social-float"'):src.index('  <main id="content">')]
    # local links
    for a, b in [('href="/portfolio-services"', 'href="portfolio.html"'), ('href="https://willamettecarpentry.com/about/"', 'href="about.html"'),
                 ('href="/testimonials/"', 'href="testimonials.html"')]:
        main = main.replace(a, b)
    # component boundaries + section themes (live bg-trigger / data-bg="dark")
    blocks = [('<!-- Hero -->', 'HomeHero', 'hero', 'light'), ('<!-- Welcome -->', 'HomeWelcome', 'welcome', 'light'),
              ('<!-- Our Work -->', 'PortfolioCarousel', 'work', 'light'), ('<!-- As Featured In -->', 'FeaturedIn', 'featured', 'light'),
              ('<!-- Willamette Custom Carpentry -->', 'MediaSplit', 'split bg', 'dark'), ('<!-- Why Choose Us -->', 'Features', 'features', 'light'),
              ('<!-- Who We Are -->', 'WhoWeAre', 'who bg', 'dark'), ('<!-- Experience the Difference -->', 'MediaSplit', 'split split--end bg', 'dark'),
              ('<!-- Highlights -->', 'Stats', 'highlights', 'dark'), ('<!-- Customer Satisfaction + testimonials -->', 'TestimonialsSection', 'testimonials-section', 'light'),
              ('<!-- Contact -->', 'ContactSection', 'contact bg', 'light')]
    parts = []
    for i, (marker, name, cls, theme) in enumerate(blocks):
        start = main.index(marker)
        end = main.index(blocks[i + 1][0]) if i + 1 < len(blocks) else len(main)
        chunk = main[start:end].rstrip()
        chunk = chunk.replace(f'<section class="{cls}"', f'<section class="{cls}" data-theme="{theme}"', 1)
        if name == 'TestimonialsSection':
            chunk = chunk.replace('        <!-- Testimonial slider', '        <!-- ===== Component: TestimonialSlider (src/components/TestimonialSlider.astro) ===== -->\n        <!-- Testimonial slider', 1)
            chunk = chunk.replace('''        </div>

        <a class="text-btn text-btn--center testimonials-section__more"''', '''        </div>
        <!-- ===== /Component: TestimonialSlider ===== -->

        <a class="text-btn text-btn--center testimonials-section__more"''', 1)
        if name == 'ContactSection':
            chunk = chunk.replace('          <!-- Form submission', '          <!-- ===== Component: ContactForm (src/components/ContactForm.astro) ===== -->\n          <!-- Form submission', 1)
            chunk = chunk.replace('          </form>', '          </form>\n          <!-- ===== /Component: ContactForm ===== -->', 1)
        parts.append(comp(name, chunk))
    before = comp('Preloader', pre.rstrip(), '  ') + '\n'
    social_c = comp('SocialFloat', social.rstrip(), '  ')
    title = 'Custom Finish Carpentry Vancouver, WA | Willamette Carpentry'
    desc = 'Professional finish carpentry Vancouver, WA. Custom woodwork, trim installation, and quality craftsmanship for your home or business.'
    css = ['Preloader', 'SocialFloat', 'HomeHero', 'HomeWelcome', 'PortfolioCarousel', 'FeaturedIn', 'MediaSplit', 'Features', 'WhoWeAre',
           'Stats', 'TestimonialsSection', 'TestimonialSlider', 'ContactSection', 'ContactForm']
    # social float sits between the headers and <main>, as before
    global header
    _h = header
    header = lambda active: _h(active) + '\n' + social_c
    page('index.html', 'home', title, desc, css, '\n'.join(parts), ['preloader', 'hero-video', 'quotes'], before_main=before)
    header = _h

about(); portfolio(); testimonials(); careers(); contact(); staircase(); home()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else SCRATCH + '/build', 'services.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else SCRATCH + '/build', 'projects.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else SCRATCH + '/build', 'blog.py'), encoding='utf-8').read())
