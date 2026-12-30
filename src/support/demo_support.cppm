export module demo.support;

import std;
import yuri.platform;

export namespace yuri::demo {

/**
 * 复制当前示例，向界面反馈平台是否接收成功。
 * @preview copyText
 * @param source 组件源码
 * @return 写入成功时为真
 */
bool copy_text(const std::string &source) {
  return platform::clipboard_set_text(source);
}

} // namespace yuri::demo