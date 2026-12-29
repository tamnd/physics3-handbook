---
title: Hồi tiếp và ổn định
source: content/E2-electronics/06-feedback-and-stability/index.md
source_hash: "21016836"
translator: agent
reviewed_by: ""
---

::: figure fig:fbk-opening {fig=e2-06-opening width=1}
Một vòng đi qua không khí. Micrô thu một âm thanh, bộ khuếch đại làm nó lớn hơn, và loa gửi nó trở lại căn phòng. Âm thanh đi $\qty{1.0}{m}$ trong $\qty{2.9}{ms}$, nên chính âm thanh ấy lại tới micrô và đi thêm một vòng nữa. Khi mỗi lượt làm nó lớn thêm, nó lớn dần thành một tiếng rú ở một cao độ.
:::

Trong một buổi hoà nhạc ở trường, một ca sĩ cầm micrô bước lên sân khấu, và loa phát ra một tiếng rít chói tai. Một người ở bàn trộn âm vặn một núm, và tiếng rít tắt. Hiện tượng này có tên là *hồi tiếp âm thanh*, và @fig:fbk-opening cho thấy nó từ đâu ra. Micrô nghe căn phòng. Bộ khuếch đại làm cái nó nghe được lớn lên, và loa phát lại vào chính căn phòng ấy. Một phần âm thanh đó lại tới micrô, chậm vài mili giây, và đi thêm một vòng nữa.

Nếu một âm thanh quay về yếu hơn lúc đi, nó tắt dần sau vài lượt. Nếu nó quay về mạnh hơn, nó lớn lên sau mỗi lượt, cho tới khi bộ khuếch đại hết hiệu điện thế. Khi đó hệ thống rú lên. Nó rú ở một cao độ, chứ không ở mọi cao độ cùng lúc, và cao độ đổi khi micrô dời chỗ. Vậy câu hỏi của chương này là: vì sao một micrô đặt gần loa lại rú, và cao độ được chọn ra sao?

Chương 5 đã cố ý dùng cùng một kiểu vòng như thế. Một phần đầu ra của bộ khuếch đại thuật toán được đưa về đầu vào đảo, và hệ số khuếch đại trở thành tỉ số của hai điện trở. Ở đó tín hiệu quay về chống lại sự thay đổi đã gây ra nó. Trong tiếng rú, tín hiệu quay về cộng thêm vào sự thay đổi ấy. Một bộ khuếch đại chính xác và một bộ khuếch đại đang rú chỉ khác nhau ở dấu và thời điểm của cái quay về.

Trước hết chương viết hệ số khuếch đại của một vòng bất kì và tìm xem hồi tiếp mua được gì. Nó mua được một hệ số khuếch đại không phụ thuộc vào linh kiện, ít méo hơn và một dải rộng hơn. Sau đó chương theo dõi pha của vòng theo tần số. Một vòng yên ổn ở tần số thấp có thể đảo chiều hồi tiếp của nó ở tần số cao. Độ dự trữ pha cho biết vòng gần điều đó tới đâu, và nó rung bao nhiêu sau một bước nhảy. Mạch dao động là những vòng cố ý đảo chiều hồi tiếp, ở một tần số, và tiếng rú là một trong số đó. Nửa sau của chương tạo sóng vuông bằng một vòng có hai ngưỡng, mạch Schmitt, và bằng bộ định thời 555. Chương kết thúc bằng một bài thực hành đo tần số của một mạch 555 chạy bằng pin $\qty{9}{V}$.

Chương dùng hệ số khuếch đại của bộ khuếch đại thuật toán có hồi tiếp và bộ khuếch đại điốt quang ở Chương 5. Từ Chương 2, nó lấy đồ thị Bode, pha của bộ lọc RC và sự rung của mạch bậc hai.

## Mục tiêu

Sau chương này, bạn có thể:

- viết hệ số khuếch đại của một vòng có hồi tiếp, và cho biết hồi tiếp âm mua được gì và phải trả giá gì;
- tìm hệ số khuếch đại vòng của một mạch, tần số mà tại đó độ lớn của nó bằng 1 và độ dự trữ pha của nó, và từ độ dự trữ suy ra vòng rung bao nhiêu;
- giải thích vì sao bộ khuếch đại điốt quang của Chương 5 cần tụ điện nhỏ của nó;
- phát biểu điều kiện Barkhausen, và dùng nó để tìm tần số và hệ số khuếch đại của một mạch dao động cầu Wien và của một mạch dao động dịch pha;
- dự đoán cao độ của một tiếng rú từ khoảng cách giữa micrô và loa;
- dựng một mạch dao động tích thoát từ mạch Schmitt và từ bộ định thời 555, và đo tần số của nó để so với công thức trong bảng dữ liệu.

## Bạn đã sẵn sàng chưa?

Chương này dùng vòng của bộ khuếch đại thuật toán, bộ lọc thông thấp RC và sự rung của mạch bậc hai. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại @sec:opa-ideal, @sec:sig-bode và @sec:sig-second-order.

::: check chk:fbk-ready
1. Một bộ khuếch đại thuật toán có $A_0 = 25\,100$ và $\beta_\mathrm{f} = 1/101$. Tìm hệ số khuếch đại lí tưởng của nó, và hệ số khuếch đại vòng kín theo @eq:opa-loop.
2. Một bộ lọc thông thấp gồm $\qty{10}{kΩ}$ và $\qty{10}{nF}$ có tần số gãy $\qty{1.59}{kHz}$. Tìm độ lớn và pha của hệ số khuếch đại của nó tại tần số gãy và tại $\qty{15.9}{kHz}$.
3. Một mạch có $Q = 3$ nhận một bước nhảy ở đầu vào. Nó dao động khoảng bao nhiêu lần trước khi khó còn thấy sự rung? Với $Q = 1$, độ vọt lố là bao nhiêu?
4. Âm thanh đi với tốc độ $\qty{343}{m/s}$ trong không khí ở $\qty{20}{°C}$. Nó mất bao lâu để đi hết $\qty{1.0}{m}$? Tần số nào có chu kì bằng thời gian đó?
:::

## Dự đoán

::: figure fig:fbk-predict {fig=e2-06-predict width=0.8}
Một micrô cách loa $\qty{1.0}{m}$, hệ số khuếch đại được vặn lên cho tới khi hệ thống rú ở $\qty{2.4}{kHz}$. Rồi micrô dời tới $\qty{0.50}{m}$, hệ số khuếch đại giữ nguyên. Giờ âm thanh quay về trong một nửa thời gian. Tiếng rú mới có cao độ bao nhiêu?
:::

Trước khi đọc tiếp, hãy nhìn @fig:fbk-predict. Khi micrô ở $\qty{1.0}{m}$, âm thanh mất $\qty{2.9}{ms}$ để quay về, và tiếng rú ở $\qty{2.4}{kHz}$. Hãy dời micrô tới một nửa khoảng cách. Giờ âm thanh quay về trong một nửa thời gian, với áp suất gấp đôi. Cao độ có tăng gấp đôi, lên $\qty{4.8}{kHz}$ không? Nó giữ nguyên ở $\qty{2.4}{kHz}$, hay dời đi một chút? Hãy viết ra một con số và một lí do. @ex:fbk-howl-pitch cho câu trả lời.
