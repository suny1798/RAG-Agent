from config_handler import prompts_conf
from path_tool import get_abs_path
from logger_handler import logger

def load_sysytem_prompt():
    try:
        system_prompt_path = get_abs_path(prompts_conf['main_prompt_path'])
        
    except Exception as e:
        logger.error("[load_sysytem_prompt]在yaml中无main_prompt_path配置项")
        raise e

    try:
        return open(system_prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f"[加载系统提示语]读取系统提示语文件失败, 错误信息: {e}")
        raise e
    
def load_rag_prompt():
    try:
        rag_prompt_path = get_abs_path(prompts_conf['rag_summarize_prompt_path'])
        
    except Exception as e:
        logger.error("[load_rag_prompt]在yaml中无rag_summarize_prompt_path配置项")
        raise e

    try:
        return open(rag_prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f"[加载系统提示语]读取RAG提示语文件失败, 错误信息: {e}")
        raise e
def load_report_prompt():
    try:
        report_prompt_path = get_abs_path(prompts_conf['report_prompt_path'])
        
    except Exception as e:
        logger.error("[load_report_prompt]在yaml中无report_prompt_path配置项")
        raise e

    try:
        return open(report_prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f"[加载系统提示语]读取REPORT提示语文件失败, 错误信息: {e}")
        raise e
    

if __name__ == "__main__":
    # print(load_sysytem_prompt())
    # print(load_rag_prompt())
    print(load_report_prompt())