import yuri.ui;
import yuri.application;
import yuri.views.app;

using namespace yuri;

/** 挂载交互文档，代码区域由组件自己处理滚动。
 * @param app 应用实例
 */
void run_demo(const Application &app) {
  ui::Window window(1280, 862, "Yuri UI · 开发指南");
  window.set_size_limits(1080, 660);
  window.content().set_layout(new ui::layout::LayersLayout());
  ui::dsl::mount_into(window.content(), views::app::create_app());
  window.show();
  app.run();
}

int main() {
  Application::create(run_demo);
  return 0;
}