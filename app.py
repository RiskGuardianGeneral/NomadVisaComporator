import streamlit as st
import pandas as pd
import os

# Конфигурация страницы
st.set_page_config(
    page_title="Digital Nomad Visa Comparator",
    page_icon="🌍",
    layout="wide"
)

# Загрузка данных
@st.cache_data
def load_data():
    """Загрузка данных о визах из CSV файла"""
    data_path = os.path.join('data', 'visas.csv')
    df = pd.read_csv(data_path)
    return df

# Функция для подсветки лучших вариантов
def highlight_best_options(df):
    """Определяет лучшие варианты по разным критериям"""
    if len(df) == 0:
        return df

    best_indices = set()

    # Самая дешевая виза
    if 'visa_fee_usd' in df.columns:
        best_indices.add(df['visa_fee_usd'].idxmin())

    # Самый низкий порог дохода
    if 'min_income_usd' in df.columns:
        best_indices.add(df['min_income_usd'].idxmin())

    # Самый долгий срок
    if 'duration_months' in df.columns:
        best_indices.add(df['duration_months'].idxmax())

    return best_indices

# Основное приложение
def main():
    # Заголовок
    st.title("🌍 Digital Nomad Visa Comparator")
    st.markdown("*Сделано на основе исследования из Reddit. Найдите свою визу за 10 секунд.*")
    st.markdown("---")

    # Загрузка данных
    try:
        df = load_data()
    except FileNotFoundError:
        st.error("❌ Файл с данными не найден. Убедитесь, что файл data/visas.csv существует.")
        return

    # Sidebar - Фильтры
    st.sidebar.header("🔍 Фильтры")

    # Фильтр по максимальной стоимости визы
    max_fee = st.sidebar.slider(
        "💰 Максимальная стоимость визы (USD)",
        min_value=0,
        max_value=int(df['visa_fee_usd'].max()),
        value=int(df['visa_fee_usd'].max()),
        step=50
    )

    # Фильтр по минимальному доходу
    min_income = st.sidebar.slider(
        "📈 Максимальный требуемый доход (USD/мес)",
        min_value=0,
        max_value=int(df['min_income_usd'].max()),
        value=int(df['min_income_usd'].max()),
        step=250
    )

    # Фильтр по региону
    all_regions = sorted(df['region'].unique().tolist())
    selected_regions = st.sidebar.multiselect(
        "🌎 Выберите регион(ы)",
        options=all_regions,
        default=all_regions
    )

    # Фильтр по сложности
    st.sidebar.subheader("📊 Сложность оформления")
    all_complexity = sorted(df['complexity'].unique().tolist())
    selected_complexity = st.sidebar.multiselect(
        "Выберите уровень сложности",
        options=all_complexity,
        default=all_complexity
    )

    # Фильтр по family-friendly
    st.sidebar.subheader("👨‍👩‍👧‍👦 Семейные визы")
    family_filter = st.sidebar.radio(
        "Поддержка семьи",
        options=["Все", "Только с семьей", "Без семьи"],
        index=0
    )

    # Кнопка сброса фильтров
    if st.sidebar.button("🔄 Сбросить фильтры"):
        st.rerun()

    # Применение фильтров
    filtered_df = df[
        (df['visa_fee_usd'] <= max_fee) &
        (df['min_income_usd'] <= min_income) &
        (df['region'].isin(selected_regions)) &
        (df['complexity'].isin(selected_complexity))
    ].copy()

    # Применение фильтра по family-friendly
    if family_filter == "Только с семьей":
        filtered_df = filtered_df[filtered_df['family_friendly'] == 'Yes']
    elif family_filter == "Без семьи":
        filtered_df = filtered_df[filtered_df['family_friendly'] == 'No']

    # Основная область - Метрики
    if len(filtered_df) > 0:
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("📊 Найдено виз", len(filtered_df))

        with col2:
            st.metric("💰 Самая дешевая", f"${filtered_df['visa_fee_usd'].min()}")

        with col3:
            st.metric("📉 Мин. требуемый доход", f"${filtered_df['min_income_usd'].min()}")

        with col4:
            st.metric("⏱️ Макс. срок", f"{filtered_df['duration_months'].max()} мес")

        st.markdown("---")

        # Определяем лучшие варианты
        best_indices = highlight_best_options(filtered_df)

        # Добавляем колонку с маркером лучших вариантов
        filtered_df['⭐'] = filtered_df.index.map(lambda x: '✨' if x in best_indices else '')

        # Переименовываем колонки для лучшего отображения
        display_df = filtered_df.rename(columns={
            'country': 'Страна',
            'min_income_usd': 'Доход/мес ($)',
            'visa_fee_usd': 'Стоимость ($)',
            'duration_months': 'Срок (мес)',
            'complexity': 'Сложность',
            'region': 'Регион',
            'source_url': 'Ссылка',
            'family_friendly': 'Семья',
            'notes': 'Примечания'
        })

        # Сортировка по умолчанию - по стоимости визы
        display_df = display_df.sort_values('Стоимость ($)')

        # Переупорядочиваем колонки для лучшего отображения
        columns_order = ['⭐', 'Страна', 'Доход/мес ($)', 'Стоимость ($)', 'Срок (мес)', 'Сложность', 'Семья', 'Регион', 'Примечания', 'Ссылка']
        display_df = display_df[columns_order]

        # Отображение таблицы
        st.subheader(f"📋 Результаты ({len(display_df)} из {len(df)} виз)")

        # Используем st.dataframe для интерактивной сортировки
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Ссылка": st.column_config.LinkColumn(
                    "Ссылка",
                    help="Официальный источник информации",
                    max_chars=50,
                    width="small"
                ),
                "Доход/мес ($)": st.column_config.NumberColumn(
                    "Доход/мес ($)",
                    help="Минимальный требуемый ежемесячный доход",
                    format="$%d",
                    width="small"
                ),
                "Стоимость ($)": st.column_config.NumberColumn(
                    "Стоимость ($)",
                    help="Стоимость подачи заявления на визу",
                    format="$%d",
                    width="small"
                ),
                "⭐": st.column_config.TextColumn(
                    "⭐",
                    help="Лучшие варианты по различным критериям",
                    width="small"
                ),
                "Семья": st.column_config.TextColumn(
                    "Семья",
                    help="Поддержка семьи и зависимых лиц",
                    width="small"
                ),
                "Примечания": st.column_config.TextColumn(
                    "Примечания",
                    help="Дополнительная важная информация",
                    width="large"
                )
            }
        )

        # Информация о лучших вариантах
        st.info("✨ - Отмечены визы, являющиеся лучшими по одному из критериев: самая дешевая, самый низкий порог дохода, или самый долгий срок действия.")

    else:
        st.warning("⚠️ Не найдено виз, соответствующих выбранным критериям. Попробуйте изменить фильтры.")

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>💡 Данные собраны из открытых источников. Проверяйте актуальность на официальных сайтах.</p>
            <p>Создано с помощью Streamlit | Данные обновлены: 2024</p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
