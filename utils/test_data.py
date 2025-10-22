class TestData:
    """Test data for Effective Mobile tests - UPDATED FROM REAL SITE"""
    
    # Base URL
    BASE_URL = "https://effective-mobile.ru"
    
    # Expected page titles
    HOME_PAGE_TITLE = "Effective Mobile"
    ABOUT_PAGE_TITLE = "О компании"
    SERVICES_PAGE_TITLE = "Услуги"
    PROJECTS_PAGE_TITLE = "Проекты" 
    REVIEWS_PAGE_TITLE = "Отзывы"
    CONTACTS_PAGE_TITLE = "Контакты"
    
    # URL patterns - НА ОСНОВЕ РЕАЛЬНОГО САЙТА
    ABOUT_URL_PATTERN = ".*about.*|.*o-nas.*"
    SERVICES_URL_PATTERN = ".*services.*|.*uslugi.*" 
    PROJECTS_URL_PATTERN = ".*projects.*|.*proekty.*"
    REVIEWS_URL_PATTERN = ".*reviews.*|.*otzyvy.*"
    CONTACTS_URL_PATTERN = ".*contacts.*|.*kontakty.*"