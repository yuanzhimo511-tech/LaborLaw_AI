import streamlit as st
import pandas as pd


# ==============================
# 页面配置
# ==============================

st.set_page_config(
    page_title="智裁劳争",
    page_icon="⚖️",
    layout="wide"
)



# ==============================
# session状态
# ==============================

if "role" not in st.session_state:
    st.session_state.role = None


if "page" not in st.session_state:
    st.session_state.page = "home"



# ==============================
# 模拟数据
# ==============================

def get_case_result():

    return {

        "law_elements":{

            "劳动关系":
            "平台存在管理、考核及持续用工关系",

            "合同关系":
            "未签订劳动合同",

            "经济从属性":
            "劳动者收入主要来源于平台",

            "人格从属性":
            "平台制定配送规则"

        },


        "evidence":{

            "平台规则":
            "配送时间限制、评分制度",

            "交易记录":
            "平台订单流水",

            "沟通记录":
            "平台管理通知",

            "收入证明":
            "平台结算记录"

        },


        "similar_cases":[

            {
                "name":
                "某外卖骑手劳动关系确认案",

                "similarity":
                0.93,

                "fact":
                "均存在平台持续管理和算法派单",

                "evidence":
                "均包含订单记录、平台规则",

                "relation":
                "均涉及事实劳动关系认定"
            },


            {

                "name":
                "某网约车司机劳动争议案",

                "similarity":
                0.88,

                "fact":
                "均存在平台控制劳动过程",

                "evidence":
                "均具有平台流水证明",

                "relation":
                "均涉及新就业形态劳动关系"

            }

        ],



        "prediction":{

            "劳动关系":
            "较大概率成立",

            "胜诉概率":
            "85%",

            "赔偿金额":
            "8000-15000元"

        }

    }




# ==============================
# 首页
# ==============================

def home_page():


    st.title(
        "⚖️ 智裁劳争"
    )


    st.subheader(
        "面向新型劳动争议的法律大模型智能辅助平台"
    )


    st.divider()



    st.header(
        "请选择您的身份"
    )



    col1,col2=st.columns(2)



    with col1:


        if st.button(
            "👨‍⚖️ 法官端",
            use_container_width=True
        ):

            st.session_state.role="法官"

            st.session_state.page="input"

            st.rerun()



    with col2:


        if st.button(
            "👤 当事人端",
            use_container_width=True
        ):

            st.session_state.role="当事人"

            st.session_state.page="input"

            st.rerun()




# ==============================
# 案情输入页面
# ==============================

def input_page():


    st.title(
        f"📝 {st.session_state.role}案件分析"
    )


    case_text=st.text_area(

        "请输入案件事实",

        height=250,

        placeholder="""

例如：

某外卖骑手长期通过平台接单，
平台规定配送时间并进行评分，
双方未签订劳动合同，
现申请确认劳动关系。

"""

    )



    if st.button(
        "🤖 智能分析",
        type="primary"
    ):


        st.session_state.case_text=case_text


        st.session_state.page="analysis"


        st.rerun()




# ==============================
# 法官分析页面
# ==============================


def judge_page():


    result=get_case_result()



    st.title(
        "👨‍⚖️ 法官智能辅助分析端"
    )


    st.divider()



    # 法律要素

    st.header(
        "1️⃣ 法律要素抽取"
    )


    df=pd.DataFrame(

        result["law_elements"].items(),

        columns=[
            "法律要素",
            "分析结果"
        ]

    )


    st.table(df)



    st.divider()



    # 类案推送

    st.header(
        "2️⃣ 类案智能推送"
    )


    for case in result["similar_cases"]:


        with st.expander(
            case["name"]
        ):


            st.write(
                "综合相似度:"
            )

            st.progress(
                case["similarity"]
            )


            st.write(
                "📌事实要素相似:"
            )

            st.write(
                case["fact"]
            )


            st.write(
                "📌证据结构相似:"
            )

            st.write(
                case["evidence"]
            )


            st.write(
                "📌法律关系相似:"
            )

            st.write(
                case["relation"]
            )



    st.divider()



    # 证据结构

    st.header(
        "3️⃣ 证据结构分析"
    )


    evidence_df=pd.DataFrame(

        result["evidence"].items(),

        columns=[
            "证据类型",
            "作用"
        ]

    )


    st.dataframe(
        evidence_df,
        use_container_width=True
    )





# ==============================
# 当事人分析页面
# ==============================

def user_page():


    result=get_case_result()


    st.title(
        "👤 当事人智能法律咨询端"
    )



    # Top10案例


    st.header(
        "1️⃣ Top-10相似案件"
    )


    for i in range(10):

        st.write(

            f"{i+1}. 新就业形态劳动争议案例 "

            f" 相似度 {95-i}%"

        )



    st.divider()



    #预测


    st.header(
        "2️⃣ 裁判结果预测"
    )


    col1,col2=st.columns(2)



    col1.metric(
        "劳动关系认定",
        result["prediction"]["劳动关系"]
    )


    col2.metric(
        "胜诉概率",
        result["prediction"]["胜诉概率"]
    )



    st.divider()



    #赔偿预测


    st.header(
        "3️⃣ 赔偿金预测结果"
    )


    money=pd.DataFrame(

        {

        "类型":
        [
        "最低赔偿",
        "最高赔偿"
        ],


        "金额":
        [
        8000,
        15000
        ]

        }

    )


    st.bar_chart(

        money.set_index(
            "类型"
        )

    )



    st.divider()



    #调解建议


    st.header(
        "4️⃣ AI调解建议"
    )


    st.success(

"""
根据案件事实分析：

1. 双方存在一定劳动关系认定基础

2. 建议优先采用调解方式

3. 推荐赔偿范围：

8000-12000元

"""

    )





# ==============================
# 页面路由
# ==============================


if st.session_state.page=="home":

    home_page()


elif st.session_state.page=="input":

    input_page()


elif st.session_state.page=="analysis":


    if st.session_state.role=="法官":

        judge_page()


    else:

        user_page()