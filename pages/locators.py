class MainPageLocators:
    """Locators for effective-mobile.ru main page - UPDATED FROM CODE GEN"""
    
    # ===== NAVIGATION MENU =====
    NAVIGATION_MENU = "nav, .t-menu, .t398, [data-menu='yes']"
    
    # Основная навигация - ОБНОВЛЕНО ПО CODE GEN
    ABOUT_LINK = "get_by_role('link', name='[ О нас ]')"
    SERVICES_LINK = "get_by_role('link', name='[ Услуги ]')"
    PROJECTS_LINK = "get_by_role('link', name='[ Проекты ]')"
    REVIEWS_LINK = "get_by_role('link', name='[ Отзывы ]')"
    CONTACTS_LINK = "get_by_role('link', name='[ Контакты ]')"
    
    # Дополнительные кнопки
    CHOOSE_SPECIALIST_BUTTON = "get_by_role('link', name='Выбрать специалиста')"
    DETAILS_BUTTON = "get_by_role('link', name='Подробнее')"
    
    # ===== COMMON ELEMENTS =====
    LOGO = "get_by_role('link', name='Effective Mobile')"
    FOOTER = "footer, .t-footer"
    PAGE_TITLE = "h1, .t-title, .t-heading"
    
    # ===== CONTACT INFO =====
    PHONE_NUMBER = "a[href*='tel:'], .t-phonenumber"
    EMAIL = "a[href*='mailto:'], .t-email"
    SEND_BUTTON = "get_by_role('button', name='Отправить')"