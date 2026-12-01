# All facts sourced in /workspace/lead-v4of/notes.md
BASE='https://rgwebd.github.io/poucherlaw/'
NAME='The Law Office of Allen L. Poucher, Jr., P.A.'
SHORT='Poucher Law'
ATTY='Allen L. Poucher, Jr.'
PHONE='(904) 389-2200'; TEL='+19043892200'
EMAIL='admin@poucherlaw.com'  # their own website
STREET='2257 Riverside Ave'; CITY='Jacksonville'; REGION='FL'; ZIP='32204'
ADDR=f'{STREET}, {CITY}, {REGION} {ZIP}'
LAT,LNG=30.3103758,-81.6856287
MAPS='https://www.google.com/maps/dir/?api=1&destination=2257+Riverside+Ave,+Jacksonville,+FL+32204'
EMBED=f'https://maps.google.com/maps?q={LAT},{LNG}&z=16&output=embed'
GOOGLE='https://g.page/r/Ca5BECTfQa32EAE'
RATING='4.4'; REVIEWS='20'
BAR_URL='https://www.floridabar.org/directories/find-mbr/profile/?num=308617'
HOURS=[('Monday','9 AM – 5 PM'),('Tuesday','9 AM – 5 PM'),('Wednesday','9 AM – 5 PM'),('Thursday','9 AM – 5 PM'),('Friday','Closed'),('Saturday','Closed'),('Sunday','Closed')]
# JS hours: 0=Sun..6=Sat -> [open_min, close_min] or None
HOURS_JS='{"1":[540,1020],"2":[540,1020],"3":[540,1020],"4":[540,1020]}'
LEAD=('Working through legal matters can be exhausting. You may have many questions, but not know where to find the answers. '
      'At Poucher Law, we work closely with clients to help them find the answers they need.')
QUOTE=('I utilize a holistic approach to Estate Planning, Elder Law, and Disability Law to identify and implement a family plan for you '
       'tailored to address you or your family’s particular circumstances. Our planning is designed to utilize and resolve your particular challenges.')
# Practice areas exactly as their website lists them (homepage + practice-areas page). id, name, situation (fingerpost), their words, their sub-items
AREAS=[
 ('elder','Elder Law & Long Term Care Planning','Planning for a parent’s long-term care',
  'Elder law planning includes documents, Medicaid planning and qualification, VA Benefits planning and qualification and long term care planning. We work closely with clients to help them find answers.',
  ['Elder Law Documents','Long Term Care Planning and Guidance','Estate Planning','Medicaid Planning and Qualifications','Veteran Benefits and Qualifications']),
 ('estate','Estate Planning','I want a will, a trust or advance directives',
  'Estate planning can include early or transitional planning to help you and your family. It includes wills, trusts and advanced directives. We work closely with clients to help them find answers.',
  ['Early Estate Planning','Transitional Estate Planning','Wills, Trusts, Advanced Directives and Comprehensive Estate Planning','Special Needs and Disabilities Trusts']),
 ('medicaid','Medicaid Planning','Paying for nursing-home or long-term care',
  'Elder law planning includes documents, Medicaid planning and qualification, VA Benefits planning and qualification and long term care planning.',
  ['Medicaid Planning and Qualifications','Medicaid Application and Appeals (fair hearing)']),
 ('probate','Probate & Guardianship','A loved one passed, or can’t manage on their own',
  'We know the loss of a loved one is hard. You will be treated with courtesy…',
  ['Probate of Estates','Guardianship and Disabilities']),
 ('va','VA Benefits Planning','I’m a veteran or a surviving spouse',
  'We work to help all veterans and their families receive the benefits they deserve.',
  ['Veteran Benefits and Qualifications','Veterans Benefits Appeals']),
 ('realestate','Real Estate','A property, closing or title question',
  '…real estate closings, real estate litigation and clearing of title, eminent domain and investor representation.',
  ['Real Estate Litigation and Clearing of Title','Eminent Domain','Investor Representation']),
 ('ssd','Social Security Disability','I can’t work because of a disability',
  '…I have undertaken extensive research and study into the changes in Medicaid qualification, SSI and Social Security Disability qualifications, VA Benefits…',
  ['Social Security Disability']),
]
# Their own VA list (veterans-services page)
VA_LIST=['Pension','Funeral and burial costs','Mortgage, if you default on a VA loan','Retrofitting your home if you are disabled','Education, through earning credits as you serve','Supplemental care or funds for those that are disabled']
# Allen's own advice (meet-our-team page) -> checklist
CHECK=[
 ('policies','Write down your benefits policies and the purpose of each, private or government based.'),
 ('medsupp','Have you bought a Medicare supplement? Note it.'),
 ('employer','What are you entitled to receive from a past employer?'),
 ('veteran','Are you a veteran, and do your family members qualify for VA benefits and healthcare?'),
 ('assets','Start with a list of your assets…'),
 ('liabilities','…then your liabilities.'),
 ('directives','Do you have Advance Directives: a Living Will, a Healthcare Surrogate and a Power of Attorney?'),
]
STORY=[
 'In the mid 1990’s, a close friend and mentor developed diabetes which required frequent surgical procedures. I urged him to create his Advance Directives, such as a Living Will and the appointment of a Healthcare Surrogate and Power of Attorney. … Despite my pleas, he kept putting it off.',
 'This experience convinced me to begin focusing my law practice on estate planning and elder law, probate and guardianships to help keep others from going through the same misery that my friend suffered through.',
]
GOAL='I am here to assist individuals with moving into their retirement years with financial certainty and the dignity of self determination.'
PAGES=[('index.html','Home'),('practice-areas.html','Practice Areas'),('va-benefits.html','Veterans'),('the-office.html','The Office'),('visit.html','Visit')]
SLUG={'elder':'elder-law.html','estate':'estate-planning.html','medicaid':'medicaid-planning.html','probate':'probate-guardianship.html','va':'va-benefits.html','realestate':'real-estate.html','ssd':'social-security-disability.html'}
