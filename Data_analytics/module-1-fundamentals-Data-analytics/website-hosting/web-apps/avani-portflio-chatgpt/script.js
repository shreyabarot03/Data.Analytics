const menuToggle = document.getElementById('menuToggle');
const navLinks = document.getElementById('navLinks');
menuToggle.addEventListener('click', () => {
  const opened = navLinks.classList.toggle('show');
  menuToggle.setAttribute('aria-expanded', String(opened));
});
navLinks.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
  navLinks.classList.remove('show');
  menuToggle.setAttribute('aria-expanded', 'false');
}));
document.getElementById('year').textContent = new Date().getFullYear();

const projects = {
  sales: {
    tag: 'BUSINESS INTELLIGENCE / POWER BI',
    title: 'Sales Performance Dashboard',
    description: 'A sample dashboard concept for monitoring sales performance across time, regions, and product categories. The goal is to help a sales manager quickly understand what is driving revenue and where attention is needed.',
    bullets: ['Import and clean sales records; standardise dates, categories, and region names.', 'Create measures for total sales, orders, average order value, and month-over-month change.', 'Build interactive views with date, region, and product filters.', 'Summarise key movements and propose follow-up questions for the sales team.'],
    tools: ['Power BI', 'Power Query', 'DAX', 'Excel']
  },
  customer: {
    tag: 'CUSTOMER ANALYTICS / PYTHON',
    title: 'Customer Behaviour Analysis',
    description: 'An exploratory analysis concept that studies customer segments, purchase frequency, and basket behaviour to surface potential retention and engagement opportunities.',
    bullets: ['Inspect missing values, duplicates, and inconsistent customer records.', 'Use Pandas to calculate customer-level metrics and purchase frequency.', 'Explore distributions and segment differences with visualisations.', 'Translate findings into testable ideas for customer engagement.'],
    tools: ['Python', 'Pandas', 'NumPy', 'Seaborn', 'Jupyter Notebook']
  },
  hr: {
    tag: 'PEOPLE ANALYTICS / SQL',
    title: 'HR Analytics Overview',
    description: 'A people analytics dashboard concept that gives HR teams a structured view of headcount, department distribution, employee tenure, and attrition indicators.',
    bullets: ['Query employee and department tables using joins and aggregations.', 'Define consistent headcount, tenure, and attrition metrics.', 'Compare patterns across departments and employee groups.', 'Design a dashboard to support workforce planning discussions.'],
    tools: ['SQL', 'MySQL', 'Power BI', 'Excel']
  },
  retail: {
    tag: 'EXPLORATORY DATA ANALYSIS / RETAIL',
    title: 'Retail Store Insights',
    description: 'A retail analysis concept focused on transaction trends, product category contribution, and seasonal patterns that can inform inventory and merchandising decisions.',
    bullets: ['Combine transaction, product, and date information into an analysis table.', 'Use SQL and Excel to calculate revenue, quantity, and category contribution.', 'Identify high-performing products and periods with stronger demand.', 'Present concise observations and recommendations for further validation.'],
    tools: ['Excel', 'SQL', 'MySQL', 'Charts']
  }
};
const modal = document.getElementById('projectModal');
const modalTitle = document.getElementById('modalTitle');
const modalDescription = document.getElementById('modalDescription');
const modalBullets = document.getElementById('modalBullets');
const modalTools = document.getElementById('modalTools');
function openProject(key) {
  const project = projects[key];
  if (!project) return;
  document.getElementById('modalTag').textContent = project.tag;
  modalTitle.textContent = project.title;
  modalDescription.textContent = project.description;
  modalBullets.replaceChildren(...project.bullets.map(item => {
    const li = document.createElement('li'); li.textContent = item; return li;
  }));
  modalTools.replaceChildren(...project.tools.map(item => {
    const span = document.createElement('span'); span.textContent = item; return span;
  }));
  modal.classList.add('open');
  modal.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
  document.getElementById('modalClose').focus();
}
function closeProject() {
  modal.classList.remove('open');
  modal.setAttribute('aria-hidden', 'true');
  document.body.style.overflow = '';
}
document.querySelectorAll('[data-open]').forEach(button => button.addEventListener('click', () => openProject(button.dataset.open)));
document.getElementById('modalClose').addEventListener('click', closeProject);
modal.querySelector('[data-close]').addEventListener('click', closeProject);
document.addEventListener('keydown', event => { if (event.key === 'Escape' && modal.classList.contains('open')) closeProject(); });

document.getElementById('contactForm').addEventListener('submit', event => {
  event.preventDefault();
  const form = event.currentTarget;
  if (!form.reportValidity()) return;
  const data = new FormData(form);
  const recipient = 'avani.bhatt@example.com'; // Replace with Avani's real email.
  const subject = encodeURIComponent(data.get('subject'));
  const body = encodeURIComponent(`Name: ${data.get('name')}\nEmail: ${data.get('email')}\n\n${data.get('message')}`);
  document.getElementById('formNote').textContent = 'Opening your email application with the message. For direct website submissions, connect a backend or form service.';
  window.location.href = `mailto:${recipient}?subject=${subject}&body=${body}`;
});
