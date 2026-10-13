# Povarenok.ru Android Application - Architectural Plan

## Общая архитектура

Приложение следует Clean Architecture принципам с división на слои:
- **Presentation Layer** (UI, ViewModel, Navigation)
- **Domain Layer** (Use cases, Business logic, Repository interfaces)
- **Data Layer** (Local and Remote data sources, Repositories implementation)
- **DI Layer** (Dependency Injection with Hilt)
- **Sync Layer** (WorkManager-based synchronization)

## Структура проекта

```
app
├── data
│   ├── local           # Room database, DAOs, entities
│   │   ├── dao
│   │   ├── entities
│   │   └── converters
│   ├── remote          # Retrofit services, API models, network utilities
│   │   ├── api
│   │   ├── model
│   │   ├── interceptors
│   │   └── utils
│   └── repository      # Repository implementations combining local & remote
│       ├── cookbook
│       ├── recipe
│       ├── search
│       ├── auth
│       └── user
├── domain
│   ├── model           # Pure business objects (independent of Android/frameworks)
│   │   ├── recipe
│   │   ├── user
│   │   └── cookbook
│   ├── repository      # Interfaces defining contracts for data operations
│   │   ├── cookbook
│   │   ├── recipe
│   │   ├── search
│   │   ├── auth
│   │   └── user
│   └── usecase         # Application-specific business logic
│       ├── cookbook
│       ├── recipe
│       ├── search
│       ├── auth
│       └── user
├── presentation
│   ├── ui              # Jetpack Compose screens and components
│   │   ├── auth
│   │   ├── home
│   │   ├── search
│   │   ├── recipe
│   │   ├── cookbook
│   │   ├── profile
│   │   └── settings
│   ├── navigation      # Navigation graph and arguments
│   │   ├── graph
│   │   └── arguments
│   ├── viewmodel       # ViewModels tied to UI screens
│   │   ├── auth
│   │   ├── home
│   │   ├── recipe
│   │   ├── cookbook
│   │   ├── search
│   │   ├── profile
│   │   └── settings
│   └── state           # UI state objects (sealed classes for loading/error/success)
│       ├── auth
│       ├── home
│       ├── recipe
│       ├── cookbook
│       ├── search
│       ├── profile
│       └── settings
├── sync
│   ├── manager         # SyncManager coordinating sync operations
│   ├── scheduler       # WorkManager setup and periodic sync tasks
│   ├── strategies      # Different sync strategies (full, incremental, conflict resolution)
│   └── model           # Sync-specific data models and enums
└── di                  # Hilt modules and components
    ├── modules
    └── components
```

## Архитектурные решения по слоям

### Domain Layer (Ядро прикладной логики)

**Модели:**
- Все модели - чистые Kotlin data classes без Android аннотаций
- Обеспечивают независимость от фреймворков и платформ
- Содержат только бизнес-логика, нет сетевых или БД зависимостей

**Репозитории (интерфейсы):**
- Определяют контракт операций с данными
- Возвращают типы из domain модели
- Используют Kotlin Flow для реактивных операций
- Примеры методов:
  ```kotlin
  interface RecipeRepository {
      fun getRecipeById(id: String): Flow<Result<Recipe>>
      fun searchRecipes(query: SearchQuery): Flow<Result<PagedList<Recipe>>>
      fun getCookbook(recipes: Flow<Result<List<Recipe>>>)
      fun addToCookbook(recipeId: String): Flow<Result<Unit>>
  }
  ```

**Use cases:**
- Инкапсулируют yksittäinen бизнес-операция
- Получают зависимости через конструктор (repository interfaces)
- Возвращают результат выполнения
- Примеры:
  ```kotlin
  class GetRecipeUseCase(
      private val recipeRepository: RecipeRepository
  ) {
      suspend fun execute(recipeId: String): Result<Recipe> =
          recipeRepository.getRecipeById(recipeId)
  }
  ```

### Data Layer (Реализация доступа к данным)

**Remote 데이터 источник:**
- Retrofit + OkHttp для сетевых запросов
- Moshi или Gson для парсинга JSON
- Обработка ошибок, повторных попыток, таймаутов
- Интерцепторы для добавления auth токенов, логирования

**Local 데이터 источник:**
- Room Database для локального хранения
- DAO интерфейсы для доступа к данным
- TypeConverters для сложных типов (списки, даты и т.д.)
- Стратегии разрешения конфликтов при синхронизации

**Репозитории (реализация):**
- Implementation of domain repository interfaces
- Комбинируют локальные и удаленные источники данных
- Реализуют кэширующую логику (чтение из БД, обновление из сети)
- Обрабатывают сценарии off/online работы
- Пример стратегии:
  ```kotlin
  class CookbookRepositoryImpl(
      private val cookbookRemoteDataSource: CookbookRemoteDataSource,
      private val cookbookLocalDataSource: CookbookLocalDataSource
  ) : CookbookRepository {
      
      override fun getCookbook(): Flow<Result<List<Recipe>>> = 
          // Попытка получить из локальной БД сначала
          cookbookLocalDataSource.getCookbook()
              .catch { remoteData -> 
                  // Если локально нет данных или ошибка - получаем из сети
                  cookbookRemoteDataSource.getCookbook()
                      .onSuccess { remoteRecipes ->
                          // Сохраняем в локальную БД для будущего использования
                          cookbookLocalDataSource.saveRecipes(remoteRecipes)
                      }
              }
              .flattenMerge { 
                  // Объединяем потоки локальных и удаленных данных
                  if (it.isSuccess) emit(it) 
                  else emptyFlow()
              }
  }
  ```

### Presentation Layer (UI и представление)

**Jetpack Compose UI:**
- Декларативный UI с акцентом на производительность
- Использование Material 3 компонентов
- Адаптивный дизайн для разных размеров экранов
- Особые состояния: loading, error, success, empty

**ViewModel:**
- Хранит и управляет UI-related данными в потокобезопасном manner
- Выполняет use cases и обновляет состояние UI
- Выживает при конфигурационных изменениях
- Пример:
  ```kotlin
  class RecipeViewModel(
      private val getRecipeUseCase: GetRecipeUseCase,
      private val addToCookbookUseCase: AddToCookbookUseCase
  ) : ViewModel() {
      
      private val _uiState = MutableStateFlow<RecipeUiState>(RecipeUiState.Loading)
      val uiState: StateFlow<RecipeUiState> = _uiState.asStateFlow()
      
      fun loadRecipe(recipeId: String) {
          viewModelScope.launch {
              _uiState.value = RecipeUiState.Loading
              when (val result = getRecipeUseCase.execute(recipeId)) {
                  is Result.Success -> _uiState.value = RecipeUiState.Success(result.getOrThrow())
                  is Result.Error -> _uiState.value = RecipeUiState.Error(result.exceptionOrNull())
              }
          }
      }
      
      fun addToCookbook(recipeId: String) {
          viewModelScope.launch {
              when (val result = addToCookbookUseCase.execute(recipeId)) {
                  is Result.Success -> /* Show success snackbar */
                  is Result.Error -> /* Show error snackbar */
              }
          }
      }
  }
  ```

**Навигация:**
- Navigation Compose с типобезопасными аргументами
- Bottom Navigation с 4 основными пунктами: Главная, Поиск, Поваренная книга, Профиль
- Вложенные навигационные графики для сложных потоков (например, процесс приготовления)
- Диплинк support для открытия конкретных рецептов из уведомлений или браузера

### Ди зависимость внедрения (DI)

**Hilt для внедрения зависимостей:**
- @Singleton компоненты: сетевые клиенты, базы данных, менеджеры синхронизации
- @ActivityRetainedScoped компоненты: ViewModels, навигация
- @ActivityScoped компоненты: репозитории, use cases с коротким жизненным циклом
- Модули для каждого слоя: сетевые модули, БД модули, репозиторий модули

### Синхронизация

**WorkManager:**
- Периодическая синхронизация каждые 6-12 часов (в зависимости от политики энергопотребления)
- Синхронизация при запуске приложения
- Синхронизация при открытии Поваренной книги
- Синхронизация по pull-to-refresh
- Отложенные операции при отсутствии сети

**Стратегии синхронизации:**
1. **Server → Local**: Приложение получает изменения с сервера и обновляет локальную БД
2. **Local → Server**: Отправляет локальные изменения на сервер
3. **Разрешение конфликтов**: 
   - Последнее изменение побеждает (timestamp-based)
   - Пользователь решает в случае значительных конфликтов
   - Специфические правила для разных типов данных

**Менеджер синхронизации:**
- Координирует все операции синхронизации
- Отслеживает статус синхронизации (в процессе, успешно, ошибка)
- Управляет очередью операций, которые должны быть отправлены при восстановлении соединения
- Обрабатывает истечение сессии и повторную авторизацию

### Архитектурные решения для конкретных функций

#### Авторизация
- Использование EncryptedSharedPreferences для хранения токенов
- Автоматическое обновление токенов через refresh token mechanism
- Обработка истечения сессии: автоматический переход на экран логина
- Безопасное очищение данных при выходе

#### Поваренная книга
- Локальное кэширование рецептов для offline доступа
- Отметка синхронизированных vs несинхронизированных рецептов
- Оптимистическое UI обновление при добавлении/удалении
- Индикаторы синхронизации: синхронизируется, синхронизировано, ошибка

#### Режим приготовления
- Отдельный экран с упрощенным интерфейсом
- Крупный шрифт для текста инструкций
- Кнопки Назад/Далее для перехода между шагами
- Отключение автоматического выключения экрана во время приготовления

#### Изображения
- Coil для загрузки и кэширования изображений
- Placeholder изображения во время загрузки
- Стратегии кеширования: память + диск
- Обработка ошибок загрузки изображений gracеfully

#### Поиск и фильтрация
- Debounced текстовый поиск для уменьшения количества запросов
- Сохранение истории поискаlocal
- Фильтры в реальном времени без необходимости отправки каждого изменения на сервер
- Infinite scroll/pagination для больших наборов результатов

## Технологический стек

**Обязательные компоненты:**
- Kotlin 1.8+
- Android SDK minVersion 21 (Android 5.0) - целевая версия 33 (Android 13)
- Jetpack Compose 1.5+
- Material 3
- Room для локальной БД
- Retrofit + OkHttp для сетевых запросов
- Moshi или Gson для JSON парсинга
- Kotlin Coroutines + Flow для асинхронности
- Hilt для dependency injection
- WorkManager для фоновой синхронизации
- Coil для загрузки изображений
- Datastore или EncryptedSharedPreferences для безопасного храненияCredentials
- Timber для логирования

**Опциональные компоненты (если потребуется):**
- Paging 3 для расширенной пагинации
- CameraX (если планируется функция загрузки рецептов с фото)
- Biometric prompt для биометрической аутентификации
- Настроенная Crashlytics для отслеживания ошибок
- Firebase Analytics для аналитики использования

## Модели данных

### Recipe (Рецепт)
```kotlin
data class Recipe(
    val id: String,
    val title: String,
    val author: String,
    val authorId: String?,
    val rating: Float,
    val votesCount: Int,
    val prepTime: String, // ISO 8601 duration или читаемая строка
    val servings: Int,
    val ingredients: List<Ingredient>,
    val steps: List<Step>,
    val images: List<String>, // URLс
    val categories: List<String>,
    val tags: List<String>,
    val publishedAt: Long, // Unix timestamp
    val createdAt: Long,
    val updatedAt: Long
)

data class Ingredient(
    val name: String,
    val amount: String,
    val unit: String?,
    val notes: String? // например, "мелко нарезать"
)

data class Step(
    val stepNumber: Int,
    val description: String,
    val imageUrl: String? // изображение для конкретного шага
)
```

### CookbookItem (Элемент Поваренной книги)
```kotlin
data class CookbookItem(
    val recipeId: String,
    val addedAt: Long, // Когда добавлено в поваренную книгу
    val synced: Boolean, // Синхронно с сервером
    val serverId: String? // ID на сервере, если отличается от локального
)
```

### User
```kotlin
data class User(
    val id: String,
    val username: String,
    val email: String?,
    val avatarUrl: String?,
    val bio: String?,
    val cookbookCount: Int,
    val recipeCount: Int,
    val followerCount: Int,
    val followingCount: Int,
    val createdAt: Long
)
```

### SearchQuery
```kotlin
data class SearchQuery(
    val query: String?,
    val ingredients: List<String>?,
    val categoryId: String?,
    val tags: List<String>?,
    val sortBy: SortBy?,
    val page: Int = 1,
    val pageSize: Int = 20
)

enum class SortBy {
    RELEVANCE,
    NEWEST,
    POPULARITY,
    RATING
}
```

## Обработку особых случаев

### Режим offline
- Проверка доступности сети перед каждым сетевым запросом
- Автоматический переход в offline режим при потере соединения
- Четкие индикаторы offline состояния в UI
- Очередь операций, ожидающих отправки при восстановлении соединения
- Информирование пользователя о том, что некоторые действия будут выполнены позже

### Обработка ошибок
- Hierarchy of errors: сетевые ошибки, ошибки авторизации, ошибки сервера, неизвестные ошибки
- Пользовательские сообщения вместо технических деталей
- Повторные попытки для временных сетевых ошибок
- Специальная обработка 401 (истечение сессии) → принудительный logout и перенаправление на логин
- Логирование технических деталей только в debug режиме

### Ограничение скорости запросов (Rate Limiting)
- Клиент-side ограничение частоты запросов
- Экспоненциальная задержка при повторных попытках после rate limiting ошибок
- Уведомление пользователя о необходимости подождать перед повторной попыткой
- Кеширование результатов для уменьшения количества реальных запросов

## План реализации по этапам

### Этап 1: Foundation (Weeks 1-2)
- Настройка проекта, зависимости, базовая архитектура
- Реализация DI (Hilt) и базовые модули
- Создание основных моделей данных
- Базовая навигация с заглушками экранов

### Этап 2: Auth and Network (Weeks 3-4)
- Реализация авторизации и управление сессией
- Сетевой слой с Retrofit и обработкой ошибок
- Базовые репозитории для авторизации и профиля
- Экраны логина, регистрации, профиля

### Этап 3: Recipe Core (Weeks 5-6)
- Рецептовый домен и репозитории
- Экраны списка рецептов и детального просмотра рецепта
- Интеграция с Room для локального кеширования
- Базовая загрузка изображений с Coil

### Этап 4: Cookbook and Search (Weeks 7-8)
- Поваренная книга функционал
- Поиск рецептов и фильтрация
- Экраны Поваренной книги и поиска
- Реализация базовой синхронизации

### Этап 5: Advanced Features (Weeks 9-10)
- Режим приготовления
- Комментарии и оценки
- Расширенная синхронизация с разрешением конфликтов
- Периодическая фоновая синхронизация через WorkManager

### Этап 6: Polish and Testing (Weeks 11-12)
- UI/UX улучшения и анимации
- Комплексное тестирование (unit, integration, UI)
- Оптимизация производительности
- Подготовка релиз-сборки и публикация

## Критические технические риски и mitigation strategies

### Риск 1: Отсутствие публичного API или строгая anti-bot защита
- **Вероятность**: Средняя (на основании начальных 403 ответов)
- **Impact**: Высокий - может потребоваться фундаментальная переработка
- **Mitigation**: 
  - Создать абстракцию слоя данных с возможностью подмены реализации
  - Иметь резервный план с использованием ufficialiго приложения через доступные API
  - Разработать минимально жизнеспособную версию с базовыми функциями чтения
  - Регулярно валидировать предположения о доступности эндпоинтов

### Риск 2: Изменения в структуре сайта или API без обратной совместимости
- **Вероятность**: N/A для веб-сайтов (высокая для неофициальных API)
- **Impact**: Средний
- **Mitigation**:
  - Гибкие парсеры с fallback значениями
  - Версионирование API запросов (если возможно)
  - Мониторинг ответа и адаптация парсеров
  - Автоматические тесты для критических эндпоинтов

### Риск 3: Проблемы с производительностью нацелевых устройствах
- **Вероятность**: Низкая (Xiaomi 14T является флагманским устройством)
- **Impact**: Средний
- **Mitigation**:
  - Early и częстая профилировка на реальном устройстве или эмуляторе с похожими характеристиками
  - Оптимизация изображений и списков с самого начала
  - Использование základních оптимизаций Compose (стойкие ключи, правильное использование состояний)
  - Базовая настройка основных памяти и CPU профайлеров

### Риск 4: Сложность управления состоянием при онлайн/offline переходе
- **Вероятность**: Средняя
- **Impact**: Средний
- **Mitigation**:
  - Четкое разделение ответственности между слоями
  - Использование проверенных паттернов для управляемого состояния
  - Комплексное тестирование переходных состояний
  - Пилотная реализация и отработка базовых сценариев первыми