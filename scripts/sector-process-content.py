"""Sector-specific step copy inside the shared four-step delivery component."""
from html import escape
import re

SECTOR_STEPS = {
    'recruitment-agencies': [
        ('Tell us about your agency', 'Share your specialisms, branding and the clients and candidates you want to reach. We agree your pages and any extras.'),
        ('We build your website', 'We bring your branding, pages and vacancies together, with clear routes for clients and candidates.'),
        ('Review your agency website', 'Check your private preview, vacancy pages and enquiry routes, then request your revisions.'),
        ('Launch your agency online', 'Once you’re happy, we connect your domain and put your recruitment website live.'),
    ],
    'trades-construction': [
        ('Tell us about your trade', 'Share your services, working area, branding and photographs of your recent projects.'),
        ('We showcase your work', 'We build clear service pages and project examples, with simple routes to request a quote.'),
        ('Review your new website', 'Check your services, project photos and contact details, then tell us what needs refining.'),
        ('Ready for local enquiries', 'Once approved, we connect your domain and launch your trade website for customers to find.'),
    ],
    'beauty-wellness': [
        ('Tell us about your business', 'Share your treatments, branding and photographs of your team and space.'),
        ('We bring your look online', 'We present your treatment menu, people and space, with clear contact and enquiry routes.'),
        ('Review every detail', 'Check your treatment details, imagery and contact information, then request your revisions.'),
        ('Welcome your next client', 'Once approved, we connect your domain and launch your beauty or wellness website.'),
    ],
    'healthcare-care': [
        ('Tell us about your care', 'Share your care services, the people you support and the information families need.'),
        ('We introduce your service', 'We build clear care pages, team introductions and straightforward routes for enquiries.'),
        ('Review your care website', 'Check service information, team details and approved credentials, then share your feedback.'),
        ('Help people find your care', 'Once approved, we connect your domain and put your care website online.'),
    ],
    'property-estate-agents': [
        ('Tell us about your agency', 'Share your property services, areas covered, branding and the content you want to show.'),
        ('We build your online presence', 'We present your services, local knowledge and agency, with clear routes for property enquiries.'),
        ('Review your agency website', 'Check your service pages, imagery and enquiry details, then request your refinements.'),
        ('Open your digital door', 'Once approved, we connect your domain and launch your property agency website.'),
    ],
    'food-hospitality': [
        ('Tell us about your venue', 'Share your menu, opening hours, location and photographs that capture your atmosphere.'),
        ('We give guests a taste', 'We bring your food, venue and practical details together, with clear contact routes.'),
        ('Review before opening online', 'Check menus, opening times, photos and contact details, then request your changes.'),
        ('Welcome your next guest', 'Once approved, we connect your domain and launch your hospitality website.'),
    ],
    'accountants-bookkeepers': [
        ('Tell us about your practice', 'Share your accounting services, the clients you help and the people behind your practice.'),
        ('We explain your expertise', 'We build clear service pages and team introductions, making it easy for clients to enquire.'),
        ('Review your practice website', 'Check your services, credentials and contact details, then share your feedback.'),
        ('Ready for new clients', 'Once approved, we connect your domain and launch your accounting or bookkeeping website.'),
    ],
    'cleaning-companies': [
        ('Tell us what you clean', 'Share your cleaning services, areas covered and the homes or businesses you work with.'),
        ('We make your services clear', 'We show what you offer, where you work and how customers can request a quote.'),
        ('Review your new website', 'Check your service details, coverage and enquiry routes, then request your changes.'),
        ('Ready for fresh enquiries', 'Once approved, we connect your domain and put your cleaning website live.'),
    ],
    'solicitors-law-firms': [
        ('Tell us about your firm', 'Share your practice areas, team profiles and the clients you support.'),
        ('We introduce your expertise', 'We build clear legal service pages and solicitor profiles, with straightforward enquiry routes.'),
        ('Review your firm’s website', 'Check practice details, profiles and approved credentials, then tell us what needs refining.'),
        ('Ready for client enquiries', 'Once approved, we connect your domain and launch your law firm’s website.'),
    ],
    'security-companies': [
        ('Tell us what you protect', 'Share your security services, coverage, sectors and approved business credentials.'),
        ('We show your capabilities', 'We present your services and experience, with clear routes for prospective clients to enquire.'),
        ('Review your security website', 'Check services, coverage and credentials, then request your revisions.'),
        ('Put your business online', 'Once approved, we connect your domain and launch your security company website.'),
    ],
    'transport-logistics': [
        ('Tell us about your operation', 'Share your transport services, coverage and the fleet or team information customers need.'),
        ('We map out your services', 'We present your capabilities and coverage, with straightforward routes for transport enquiries.'),
        ('Review your new website', 'Check service information, coverage and contact details, then share your feedback.'),
        ('Get your website moving', 'Once approved, we connect your domain and launch your transport or logistics website.'),
    ],
    'consultants-professionals': [
        ('Tell us about your expertise', 'Share your services, approach and the organisations or people you help.'),
        ('We make your value clear', 'We build service pages and introduce your experience, with clear routes to start a conversation.'),
        ('Review your professional website', 'Check your service descriptions, background and contact details, then request your revisions.'),
        ('Ready for new conversations', 'Once approved, we connect your domain and launch your consultancy website.'),
    ],
}


SECTOR_STEPS.update({'garages-mechanics': [('Tell us about your services',
  'Share the repairs and servicing you offer, your workshop or service area and how drivers contact you.'),
 ('We put your services online',
  'We build clear service pages, coverage information and direct routes for vehicle enquiries.'),
 ('Review every workshop detail',
  'Check your services, photos, coverage and contact routes, then request your revisions.'),
 ('Ready for your next customer', 'Once approved, we connect your domain and launch your mechanic website.')],
 'news-media': [('Tell us about your publication',
  'Share your editorial focus, topics, audience and the content your newsroom publishes.'),
 ('We build your newsroom online',
  'We organise your stories, topic pages and contact routes around the publishing setup you agree.'),
 ('Review your publication’s website',
  'Check article layouts, categories, branding and editorial contact details, then request your '
  'revisions.'),
 ('Bring your reporting online',
  'Once approved, we connect your domain and launch your news and media website.')]})


def tailor_process(markup, slug):
    steps = iter(SECTOR_STEPS[slug])
    def replace_step(match):
        title, copy = next(steps)
        return '<h3>' + escape(title) + '</h3><p>' + escape(copy) + '</p>'
    return re.sub(r'<h3>.*?</h3><p>.*?</p>', replace_step, markup, flags=re.S)
