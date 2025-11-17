import streamlit as st
from datetime import datetime
import random

# إعدادات الصفحة
st.set_page_config(
    page_title="مطعم الذوق الشرقي",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS مخصص
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #FFFFFF;
        font-size: 50px;
        font-weight: bold;
        margin-bottom: 10px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    .sub-header {
        text-align: center;
        color: #FFD700;
        font-size: 20px;
        margin-bottom: 30px;
        font-weight: 500;
    }
    .menu-card {
        background-color: #F5F5F5;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #DC143C;
        margin: 10px 0;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        direction: rtl;
        unicode-bidi: embed;
    }
    .highlight-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 15px 0;
    }
    .game-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 30px;
        border-radius: 15px;
        margin: 20px 0;
        text-align: center;
        box-shadow: 0 8px 16px rgba(0,0,0,0.2);
    }
    .game-button {
        background-color: #FFD700;
        color: black;
        padding: 15px 30px;
        border-radius: 8px;
        font-weight: bold;
        font-size: 18px;
        margin: 10px 5px;
    }
    .discount-box {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 15px 0;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# رأس الصفحة
st.markdown('<div class="main-header">🍽 مطعم الذوق الشرقي</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">مأكولات شرقية أصيلة بأفضل جودة</div>', unsafe_allow_html=True)

# القائمة الجانبية
st.sidebar.title("🏠 القائمة الرئيسية")
page = st.sidebar.radio("اختر الصفحة", ["🏠 الرئيسية", "🍕 القائمة", "🛒 الطلب", "📞 التواصل"])
# ========== الصفحة الرئيسية ==========
if page == "🏠 الرئيسية":
    st.header("أهلاً وسهلاً بك")
    
    # صور الخلفية والمقدمة
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 80px; border-radius: 10px; text-align: center; color: white;'>
        <h1>🍽</h1>
        <h2>تجربة الطعام الفاخرة</h2>
        <p>مأكولات شرقية أصيلة بأفضل جودة</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="highlight-box">
        <h3>🌟 مطعم الذوق الشرقي</h3>
        <p>مأكولات شرقية أصيلة بأفضل جودة</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.subheader("✨ لماذا تختارنا؟")
        st.write("""
        - 👨‍🍳 طهاة محترفون بخبرة عميقة
        - 🥘 مكونات طازة ومختارة يومياً
        - 🚀 توصيل سريع وموثوق
        - 💯 جودة عالية مضمونة
        """)
    
    st.divider()
    
    # صور إضافية
    st.subheader("🎨 عينات من أطباقنا")
    img_col1, img_col2, img_col3 = st.columns(3)
    
    with img_col1:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                    padding: 40px; border-radius: 10px; text-align: center; color: white; height: 200px; display: flex; flex-direction: column; justify-content: center;'>
        <h2>🍕</h2>
        <h3>الفلافل الشهية</h3>
        <p>فلافل مقلية ذهبية وشهية</p>
        </div>
        """, unsafe_allow_html=True)
    
    with img_col2:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); 
                    padding: 40px; border-radius: 10px; text-align: center; color: white; height: 200px; display: flex; flex-direction: column; justify-content: center;'>
        <h2>🍖</h2>
        <h3>اللحم المشوي</h3>
        <p>كباب لحم مشوي بنكهة خاصة</p>
        </div>
        """, unsafe_allow_html=True)
    
    with img_col3:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); 
                    padding: 40px; border-radius: 10px; text-align: center; color: white; height: 200px; display: flex; flex-direction: column; justify-content: center;'>
        <h2>🍰</h2>
        <h3>الحلويات الشرقية</h3>
        <p>حلويات فاخرة بالجبن والفستق</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    # معلومات المطعم
    info_col1, info_col2 = st.columns(2)
    
    with info_col1:
        st.markdown("""
        ### 📍 معلومات الاتصال
        - الموقع: شارع النيل الرئيسي
        - الهاتف: +962 123 456 789
        - البريد: info@restaurant.com
        """)
    
    with info_col2:
        st.markdown("""
        ### ⏰ ساعات العمل
        - السبت - الخميس: 11 ص - 11 م
        - الجمعة: 1 ظ - 11 م
        - التوصيل: متاح طوال الأسبوع
        """)
    
    st.divider()
    
    # إحصائيات
    st.subheader("📊 إحصائياتنا")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🎯 سنوات الخبرة", "15+")
    with col2:
        st.metric("😊 العملاء الراضين", "5000+")
    with col3:
        st.metric("🍽 الأطباق", "50+")
    with col4:
        st.metric("⭐️ التقييم", "4.8/5")
        # ========== قائمة الطعام ==========
elif page == "🍕 القائمة":
    st.header("🍽 قائمة الطعام")
    
    # تصنيفات الأطباق
    category = st.selectbox(
        "اختر الفئة",
        ["الجميع", "المقبلات", "الأطباق الرئيسية", "الحلويات", "المشروبات"]
    )
    
    # بيانات الأطباق
    menu_items = {
        "المقبلات": [
            {"الاسم": "حمص بالطحينة", "السعر": 3.50, "الوصف": "حمص طازة مع طحينة"},
            {"الاسم": "الفلافل", "السعر": 2.50, "الوصف": "فلافل مقلية ذهبية"},
            {"الاسم": "الكبة", "السعر": 4.00, "الوصف": "كبة لبنانية فاخرة"},
        ],
        "الأطباق الرئيسية": [
            {"الاسم": "شاورما دجاج", "السعر": 6.50, "الوصف": "شاورما طازة وشهية"},
            {"الاسم": "كباب مشوي", "السعر": 8.00, "الوصف": "كباب لحم مشوي"},
            {"الاسم": "ملوخية بالدجاج", "السعر": 7.00, "الوصف": "ملوخية مصرية أصيلة"},
        ],
        "الحلويات": [
            {"الاسم": "البقلاوة", "السعر": 3.50, "الوصف": "حلويات سورية"},
            {"الاسم": "الكنافة", "السعر": 4.00, "الوصف": "كنافة بالجبن والفستق"},
            {"الاسم": "أم علي", "السعر": 2.50, "الوصف": "حلوى مصرية تقليدية"},
        ],
        "المشروبات": [
            {"الاسم": "عصير البرتقال", "السعر": 2.00, "الوصف": "عصير طازة"},
            {"الاسم": "الشاي", "السعر": 1.50, "الوصف": "شاي ساخن"},
            {"الاسم": "القهوة", "السعر": 2.50, "الوصف": "قهوة عربية فاخرة"},
        ],
    }
    
    if category == "الجميع":
        for cat, items in menu_items.items():
            st.subheader(f"🍴 {cat}")
            for item in items:
                with st.container():
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.write(f"{item['الاسم']}")
                        st.caption(item['الوصف'])
                    with col2:
                        st.write(f"💰 {item['السعر']} د.أ")
                st.divider()
    else:
        st.subheader(f"🍴 {category}")
        items = menu_items.get(category, [])
        for item in items:
            with st.container():
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.write(f"{item['الاسم']}")
                    st.caption(item['الوصف'])
                with col2:
                    st.write(f"💰 {item['السعر']} د.أ")
            st.divider()
            # ========== صفحة الطلب ==========
elif page == "🛒 الطلب":
    st.header("🛒 اطلب وجبتك المفضلة الآن")
    
    st.markdown("""
    <div style='background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); 
                padding: 60px; border-radius: 10px; text-align: center; color: white;'>
    <h2>🍽 جودة وسرعة في التوصيل</h2>
    <p>توصيل آمن وسريع خلال 30-45 دقيقة</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    # تهيئة state للعبة والخصم
    if 'game_won' not in st.session_state:
        st.session_state.game_won = False
    if 'game_played' not in st.session_state:
        st.session_state.game_played = False
    if 'secret_number' not in st.session_state:
        st.session_state.secret_number = random.randint(1, 10)
    if 'discount_applied' not in st.session_state:
        st.session_state.discount_applied = False
    
    # نموذج الطلب
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("👤 بيانات المُستلم")
        name = st.text_input("👤 اسمك الكامل")
        phone = st.text_input("📞 رقم هاتفك")
        address = st.text_area("📍 عنوان التوصيل")
    
    with col2:
        st.subheader("🍽 اختر طلبك")
        item = st.selectbox(
            "🍽 اختر الطبق",
            ["شاورما دجاج", "كباب مشوي", "ملوخية", "البقلاوة", "شاي"]
        )
        quantity = st.number_input("🔢 الكمية", min_value=1, value=1)
        special_requests = st.text_area("📝 ملاحظات إضافية (اختيارية)")
        delivery_type = st.radio("🚚 نوع التوصيل", ["🚗 توصيل للمنزل", "🏪 استلام من المطعم"])
    
    st.divider()
    
    # عرض الإجمالي
    price_per_item = 6.50  # السعر الافتراضي
    total_price = price_per_item * quantity
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🍽 الطبق", item)
    with col2:
        st.metric("🔢 الكمية", quantity)
    with col3:
        st.metric("💰 الإجمالي", f"{total_price:.2f} د.أ")
    
    st.divider()
    
    # اللعبة المصغرة
    if name and phone and address:
        if not st.session_state.game_played:
            st.markdown("""
            <div class="game-box">
            <h2>🎮 العبة الحظ - اربح خصم 20%!</h2>
            <p>خمّن الرقم من 1 إلى 10 واحصل على خصم 20% على أول طلب!</p>
            </div>
            """, unsafe_allow_html=True)
            
            game_col1, game_col2 = st.columns(2)
            
            with game_col1:
                st.write("اختر رقماً من 1 إلى 10:")
                user_guess = st.number_input("الرقم:", min_value=1, max_value=10, value=5, key="guess")
                
                if st.button("🎯 تخمين!", use_container_width=True):
                    st.session_state.game_played = True
                    
                    if user_guess == st.session_state.secret_number:
                        st.session_state.game_won = True
                        st.session_state.discount_applied = True
                    
                    st.rerun()
            
            with game_col2:
                st.write("نصائح للعبة:")
                st.markdown("""
                - 🎯 لديك فرصة واحدة فقط للتخمين
                - 🏆 إذا خمنت بشكل صحيح ستحصل على خصم 20%
                - 💰 الخصم يُطبق على هذا الطلب فوراً
                - 🎁 كل عميل جديد له فرصة واحدة
                """)
            
            st.divider()
        else:
            # عرض نتيجة اللعبة
            if st.session_state.discount_applied:
                st.balloons()
                st.success(f"""
                🎉🎉🎉 ألف مبروك! لقد فزت بـ 20% خصم! 🎉🎉🎉
                
                الرقم الصحيح: {st.session_state.secret_number}
                """)
            else:
                st.error(f"""
                😔 للأسف لم تفز هذه المرة!
                
                الرقم الصحيح كان: {st.session_state.secret_number}
                
                لكن لا تقلق! يمكنك إعادة المحاولة في المرة القادمة 🍀
                """)
            
            st.divider()
    
    # عرض السعر النهائي مع الخصم
        
    if st.session_state.game_played and (name and phone and address):
        if st.session_state.discount_applied:
            discount_amount = total_price * 0.20
            final_price = total_price - discount_amount
            
            st.markdown(f"""
            <div class="discount-box">
            <h3>🎉 تم تطبيق الخصم!</h3>
            السعر الأصلي: {total_price:.2f} د.أ<br>
            خصم 20%: -{discount_amount:.2f} د.أ<br>
            <h2>السعر النهائي: {final_price:.2f} د.أ</h2>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.info("لم تفز بالخصم هذه المرة، لكن يمكنك الاستمرار بالطلب")
    
    st.divider()
    
    # زر التأكيد النهائي
    if st.button("✅ تأكيد الطلب", key="order_button", use_container_width=True):
        if name and phone and address and st.session_state.game_played:
            
            final_amount = total_price
            discount_info = ""
            
            if st.session_state.discount_applied:
                final_amount = total_price * 0.80
                discount_info = f"\n✨ تم تطبيق خصم 20%: -{total_price * 0.20:.2f} د.أ"
            
            st.balloons()
            st.success(f"""
            ✅ تم استقبال طلبك بنجاح!
            
            📋 تفاصيل الطلب:
            - الاسم: {name}
            - الهاتف: {phone}
            - الطبق: {item} × {quantity}
            - السعر الأصلي: {total_price:.2f} د.أ{discount_info}
            - السعر النهائي: {final_amount:.2f} د.أ
            - طريقة التوصيل: {delivery_type}
            - ملاحظات: {special_requests if special_requests else "بدون ملاحظات"}
            
            ⏱️ سيتم توصيل طلبك خلال 30-45 دقيقة 🚀
            شكراً لاختيارك مطعم الذوق الشرقي!
            """)
        elif not st.session_state.game_played:
            st.error("⚠️ من فضلك العب اللعبة أولاً قبل تأكيد الطلب!")
        else:
            st.error("⚠️ من فضلك ملأ جميع الحقول المطلوبة (الاسم، الهاتف، العنوان)")

# ========== صفحة التواصل ==========
elif page == "📞 التواصل":
    st.header("📞 تواصل معنا")
    
    st.markdown("""
    <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                padding: 60px; border-radius: 10px; text-align: center; color: white;'>
    <h2>📞 نحن هنا لخدمتك</h2>
    <p>تواصل معنا بسهولة وسرعة</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="highlight-box">
        <h3>📍 معلومات الاتصال</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        📱 الهاتف: +962 123 456 789
        
        📧 البريد الإلكتروني: info@restaurant.com
        
        🕐 ساعات العمل:
        - السبت - الخميس: 11 ص - 11 م
        - الجمعة: 1 ظ - 11 م
        
        📌 العنوان: 
        شارع النيل الرئيسي
        
        🗺 الخدمات:
        - توصيل سريع
        - استلام من المطعم
        - حفلات وطلبات خاصة
        """)
    
    with col2:
        st.markdown("""
        <div class="highlight-box">
        <h3>💬 أرسل رسالتك</h3>
        </div>
        """, unsafe_allow_html=True)
        
        contact_name = st.text_input("👤 اسمك")
        email = st.text_input("📧 بريدك الإلكتروني")
        subject = st.text_input("📌 الموضوع")
        message = st.text_area("💬 رسالتك")
        
        if st.button("📤 إرسال الرسالة", use_container_width=True):
            if contact_name and email and subject and message:
                st.success("""
                ✅ شكراً لتواصلك معنا!
                
                📧 تم استقبال رسالتك بنجاح
                سنرد عليك في أقرب وقت ممكن
                """)
            else:
                st.error("⚠️ من فضلك ملأ جميع الحقول")
    
    st.divider()
    
    # تقييمات العملاء
    st.subheader("⭐️ تقييمات العملاء")
    review_col1, review_col2, review_col3 = st.columns(3)
    with review_col1:
        st.markdown("""
        أحمد محمد
        ⭐️⭐️⭐️⭐️⭐️
        
        "طعام لذيذ جداً وتوصيل سريع! 
        ممتاز وسأطلب منهم مجدداً"
        """)
    
    with review_col2:
        st.markdown("""
        فاطمة علي
        ⭐️⭐️⭐️⭐️⭐️
                    "خدمة عملاء رائعة ومحترفة جداً.
        أنصح به بشدة!"
        """)
    
    with review_col3:
        st.markdown("""
        محمود حسن
        ⭐️⭐️⭐️⭐️⭐️
        
        "أفضل مطعم شرقي في المدينة.
        جودة عالية وأسعار معقولة"
        """)

