module.exports = {
  title: 'Hospital · CI/CD',
  url: 'https://vladbelyaevvv.github.io',
  baseUrl: '/hits-hospital-ci/',
  i18n: {defaultLocale: 'ru', locales: ['ru']},
  presets: [['classic', {docs: {routeBasePath: '/'}, blog: false}]],
  themeConfig: {
    navbar: {title: 'Hospital', items: [
      {label: 'Запуски CI', href: 'https://github.com/vladbelyaevvv/hits-hospital-ci/actions'},
      {label: 'GitHub', href: 'https://github.com/vladbelyaevvv/hits-hospital-ci', position: 'right'}
    ]}
  }
};
