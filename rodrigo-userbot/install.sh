#!/bin/bash

# ╔══════════════════════════════════════╗
# ║     🔥  RODRIGO USERBOT             ║
# ║   مصنع تنصيب - للمالك فقط           ║
# ║   @M_A_171 | @x_aa_a               ║
# ╚══════════════════════════════════════╝

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

OWNER_PASS="Rodrigo@2024_M_A_171"
INSTALL_DIR="$HOME/rodrigo-userbot"
FACTORY_PORT=7171

banner() {
    clear
    echo -e "${CYAN}${BOLD}"
    echo "╔══════════════════════════════════════════╗"
    echo "║     🔥  R O D R I G O  🔥               ║"
    echo "║   مصنع التنصيب الرسمي                   ║"
    echo "║   المطور: @M_A_171                       ║"
    echo "║   القناة: @x_aa_a                        ║"
    echo "║   الجروب: @f_g_d_d                       ║"
    echo "╚══════════════════════════════════════════╝"
    echo -e "${NC}"
}

auth_check() {
    banner
    echo -e "${YELLOW}🔐 كلمة مرور مصنع التنصيب:${NC}"
    read -s -p "" input_pass
    echo ""
    if [ "$input_pass" != "$OWNER_PASS" ]; then
        echo -e "${RED}❌ كلمة المرور غلط! ممنوع الدخول.${NC}"
        exit 1
    fi
    echo -e "${GREEN}✅ تم التحقق - أهلاً بيك يا مالك Rodrigo 🔥${NC}"
    sleep 1
}

check_deps() {
    echo -e "\n${BLUE}🔍 جاري فحص المتطلبات...${NC}"
    commands=("python3" "pip3" "git")
    for cmd in "${commands[@]}"; do
        if command -v $cmd &> /dev/null; then
            echo -e "${GREEN}  ✅ $cmd موجود${NC}"
        else
            echo -e "${RED}  ❌ $cmd مش موجود - جاري التثبيت...${NC}"
            if [ -f /etc/debian_version ]; then
                sudo apt-get install -y $cmd 2>/dev/null
            elif [ -f /etc/redhat-release ]; then
                sudo yum install -y $cmd 2>/dev/null
            fi
        fi
    done
}

install_rodrigo() {
    banner
    echo -e "${BOLD}📦 تنصيب Rodrigo Userbot${NC}\n"
    echo -e "${CYAN}════════════════════════════════${NC}"

    read -p "📁 مسار التنصيب [$INSTALL_DIR]: " custom_dir
    INSTALL_DIR="${custom_dir:-$INSTALL_DIR}"

    echo -e "\n${YELLOW}📋 أدخل بيانات التليجرام:${NC}"
    echo -e "${CYAN}(هتلاقيهم على https://my.telegram.org)${NC}\n"

    read -p "🔑 API_ID: " api_id
    read -p "🔑 API_HASH: " api_hash
    read -p "🆔 SESSION_STRING: " session_string
    read -p "👤 OWNER_ID (أيديك): " owner_id
    read -p "📢 LOG_CHANNEL (أيدي القناة، اختياري): " log_channel
    read -p "🔤 PREFIX [.]: " prefix
    prefix="${prefix:-.}"

    echo -e "\n${BLUE}⬇️ جاري نسخ الملفات...${NC}"
    mkdir -p "$INSTALL_DIR"
    cp -r . "$INSTALL_DIR/"

    echo -e "${BLUE}⚙️ جاري إنشاء ملف الكونفيج...${NC}"
    cat > "$INSTALL_DIR/config.env" << EOF
API_ID=$api_id
API_HASH=$api_hash
SESSION_STRING=$session_string
OWNER_ID=$owner_id
LOG_CHANNEL=${log_channel:-0}
PREFIX=$prefix
SUDO_USERS=
EOF

    echo -e "${BLUE}📦 جاري تثبيت المتطلبات...${NC}"
    cd "$INSTALL_DIR"
    pip3 install -r requirements.txt -q

    echo -e "${BLUE}🚀 جاري إنشاء سكريبت التشغيل...${NC}"
    cat > "$INSTALL_DIR/start.sh" << 'STARTEOF'
#!/bin/bash
cd "$(dirname "$0")"
echo "🔥 Starting Rodrigo Userbot..."
python3 -m rodrigo
STARTEOF
    chmod +x "$INSTALL_DIR/start.sh"

    cat > "$INSTALL_DIR/rodrigo.service" << EOF
[Unit]
Description=Rodrigo Userbot
After=network.target

[Service]
Type=simple
User=$(whoami)
WorkingDirectory=$INSTALL_DIR
ExecStart=/usr/bin/python3 -m rodrigo
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

    echo -e "\n${GREEN}╔══════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║  ✅ تم تنصيب Rodrigo بنجاح! 🔥      ║${NC}"
    echo -e "${GREEN}╚══════════════════════════════════════╝${NC}"
    echo -e "\n${CYAN}📂 مسار التنصيب: ${BOLD}$INSTALL_DIR${NC}"
    echo -e "${CYAN}🚀 للتشغيل: ${BOLD}cd $INSTALL_DIR && ./start.sh${NC}"
    echo -e "${CYAN}🔧 كـ Service: ${BOLD}sudo cp rodrigo.service /etc/systemd/system/ && sudo systemctl enable --now rodrigo${NC}"
    echo -e "\n${YELLOW}🔥 Rodrigo | @x_aa_a${NC}\n"
}

update_rodrigo() {
    banner
    echo -e "${BOLD}🔄 تحديث Rodrigo${NC}\n"
    read -p "📁 مسار الروبوت: " install_path
    if [ ! -d "$install_path" ]; then
        echo -e "${RED}❌ المسار مش موجود${NC}"
        return
    fi
    cd "$install_path"
    git pull origin main
    pip3 install -r requirements.txt -q
    echo -e "${GREEN}✅ تم التحديث! أعد التشغيل.${NC}"
}

manage_service() {
    banner
    echo -e "${BOLD}⚙️ إدارة الخدمة${NC}\n"
    echo "1. تشغيل"
    echo "2. إيقاف"
    echo "3. إعادة تشغيل"
    echo "4. الحالة"
    echo "5. العودة"
    read -p "اختر: " choice
    case $choice in
        1) sudo systemctl start rodrigo && echo -e "${GREEN}✅ تشغيل${NC}" ;;
        2) sudo systemctl stop rodrigo && echo -e "${YELLOW}⏹️ إيقاف${NC}" ;;
        3) sudo systemctl restart rodrigo && echo -e "${CYAN}🔄 إعادة تشغيل${NC}" ;;
        4) sudo systemctl status rodrigo ;;
        5) return ;;
    esac
}

factory_menu() {
    while true; do
        banner
        echo -e "${BOLD}🏭 مصنع التنصيب - القائمة الرئيسية${NC}\n"
        echo -e "${CYAN}1.${NC} 📦 تنصيب Rodrigo جديد"
        echo -e "${CYAN}2.${NC} 🔄 تحديث Rodrigo"
        echo -e "${CYAN}3.${NC} ⚙️ إدارة الخدمة"
        echo -e "${CYAN}4.${NC} 📋 عرض الـ Requirements"
        echo -e "${CYAN}5.${NC} 🗑️ حذف تنصيب"
        echo -e "${CYAN}6.${NC} 🔑 تغيير كلمة المرور"
        echo -e "${CYAN}7.${NC} 🚪 خروج"
        echo ""
        read -p "اختر رقم: " choice
        case $choice in
            1) install_rodrigo ;;
            2) update_rodrigo ;;
            3) manage_service ;;
            4)
                echo -e "\n${BLUE}📋 المتطلبات:${NC}"
                cat requirements.txt
                read -p "اضغط Enter للعودة..."
                ;;
            5)
                read -p "📁 المسار: " del_path
                read -p "⚠️ مؤكد؟ (yes/no): " confirm
                if [ "$confirm" == "yes" ]; then
                    rm -rf "$del_path"
                    echo -e "${GREEN}✅ تم الحذف${NC}"
                fi
                ;;
            6)
                echo -e "${YELLOW}كلمة المرور الجديدة (عدّلها في السكريبت):${NC}"
                echo "OWNER_PASS في أول الملف"
                ;;
            7)
                echo -e "${CYAN}👋 مع السلامة! 🔥 Rodrigo${NC}"
                exit 0
                ;;
            *)
                echo -e "${RED}❌ اختيار خاطئ${NC}"
                sleep 1
                ;;
        esac
        read -p "اضغط Enter للعودة للقائمة..." 2>/dev/null || true
    done
}

main() {
    auth_check
    check_deps
    factory_menu
}

main
