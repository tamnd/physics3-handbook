---
title: Ghi chú
source: content/E3-optics/12-gratings/notes.md
source_hash: "f3c184e2"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Joseph Fraunhofer làm thủy tinh cho kính thiên văn ở München. Để đo mỗi loại thủy tinh làm lệch mỗi màu mạnh tới đâu, ông cần những mốc cố định trong quang phổ. Trong bài báo năm 1817, ông dùng các vạch tối của ánh sáng Mặt Trời. Ông đặt tên cho các vạch đậm nhất bằng chữ cái [@fraunhofer1817]. Vạch tối D trong vùng vàng của quang phổ Mặt Trời nằm đúng chỗ ngọn lửa natri phát ra ánh sáng vàng rực.
:::

::: note {for=history}
Năm 1879, Lord Rayleigh đặt câu hỏi kính quang phổ có thể cho thấy chi tiết nhỏ tới đâu [@rayleigh1879]. Ông coi hai vạch là được phân giải khi đỉnh của vạch này rơi vào điểm không đầu tiên của vạch kia. Với quy tắc này, ông tìm ra rằng cách tử có $N$ vạch, dùng ở bậc $m$, phân giải được $\lambda/(mN)$. @sec:grt-resolving đi theo đúng các bước đó.
:::

## Đi tiếp đến đâu

Cách tử là trái tim của phần lớn máy quang phổ. Từ chiếc điện thoại đặt trong hộp tới máy quang phổ của các kính thiên văn lớn, đâu cũng có cách tử. Các tập sách về nguyên tử và sao đọc những quang phổ như thế. Từ đó biết nguồn sáng làm bằng gì và chuyển động nhanh tới đâu. Chương 13 giải thích vì sao lăng kính trải các màu theo một cách khác, thông qua chiết suất của thủy tinh (@sec:lim-dispersion). Quy tắc $\mathcal{R} = mN$ có một bản sao trong mọi dụng cụ cộng nhiều bản sao bị trễ của một sóng. Quy tắc này xuất hiện lại trong etalon của Chương 9, và trong các tinh thể làm nhiễu xạ tia X.

## Dữ liệu

Bước sóng của hai vạch D trong không khí lấy từ Cơ sở dữ liệu Phổ nguyên tử của NIST [@kramida2026]. Bước rãnh của đĩa CD và đĩa DVD, cùng dung sai của chúng, lấy từ hai tiêu chuẩn [@ecma130; @ecma267]. Bước rãnh \qty{0.32}{\micro m} của đĩa Blu-ray là giá trị thông dụng của định dạng này. Các bước sóng đọc \qty{780}{nm}, \qty{650}{nm} và \qty{405}{nm} cũng vậy. Các số đọc của @ex:grt-dvd-pitch là một ví dụ tính toán, không phải một phép đo đã ghi lại. Các vạch của hiđrô, heli, natri và thủy ngân cũng lấy từ NIST [@kramida2026]. Các vạch tối của Mặt Trời lấy từ atlas Kitt Peak của Kurucz [@kurucz2005], ở bước đầy đủ của atlas gần hai vạch D. Chiết suất của không khí là công thức khớp của Edlén cho không khí tiêu chuẩn [@edlen1966]. Các số đọc của bản ghi mẫu trong @sec:grt-dvd-lab được mô phỏng từ mô hình của bài thực hành, với các tham số đã nêu. Các hàng điểm ảnh vẽ từ chúng cũng vậy. Chúng không phải là số đo. Đèn natri áp suất cao được mô tả theo bài tổng quan của Nijdam và các cộng sự [@nijdam2022]. Mọi ảnh nhiễu xạ trong các hình đều tính từ @eq:grt-pattern, @eq:grt-equation hoặc @eq:grt-order-share. Phần ánh sáng của cách tử blaze lấy từ mô hình đơn giản của @exr:grt-blaze-range. Cách tử thật chia ánh sáng theo cách còn phụ thuộc vào sự phân cực và độ sâu của rãnh.

## Các sách khác

Hecht [@hecht2017] trình bày cách tử trong chương về nhiễu xạ, với phương trình cách tử, năng suất phân giải và cách tử blaze. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017] dành riêng một chương cho cách tử và máy quang phổ. Saleh và Teich [@saleh2019] xét song song sự giao thoa của nhiều sóng bằng nhau và của nhiều sóng yếu dần. Cách trình bày này nối cách tử với etalon.
