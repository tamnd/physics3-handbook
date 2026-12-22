---
title: Dao động cưỡng bức và cộng hưởng
source: content/M2-oscillations-and-waves/03-resonance/index.md
source_hash: "ed989a14"
translator: agent
reviewed_by: ""
---

::: figure fig:rsn-opening {fig=m2-03-opening width=1}
(a) Cầu Thiên niên kỉ ở London nhìn từ trên xuống, với các nhịp dài 81, 144 và 108 m [@dallard2001]. Trong ngày khánh thành, một đám đông làm mặt cầu đung đưa sang hai bên: nhịp giữa ở tần số hơi dưới 0,5 Hz và ở 1,0 Hz, nhịp phía nam ở khoảng 0,8 Hz. Đường viền nét đứt cho thấy sự đung đưa, được phóng to nhiều lần. (b) Mặt cắt ngang mặt cầu Tacoma Narrows ngày 7 tháng 11 năm 1940, bị xoắn 35° trong gió khoảng 70 km/h, mười hai lần một phút [@fuller2000].
:::

Ngày 10 tháng 6 năm 2000, một cây cầu đi bộ mới được khánh thành bắc qua sông Thames ở London. Chỉ vài phút sau lễ khánh thành, khi có tới 2000 người trên cầu, mặt cầu bắt đầu đung đưa sang hai bên, và mọi người phải bám vào lan can để đứng vững. Hai ngày sau cây cầu bị đóng lại, và chỉ mở lại khi các kĩ sư đã lắp cho nó các bộ giảm chấn. Sáu mươi năm trước đó, ngày 7 tháng 11 năm 1940, mặt cầu Tacoma Narrows ở bang Washington xoắn qua xoắn lại trong một luồng gió đều cho tới khi gãy và rơi xuống nước. Cả hai cây cầu đều đã qua mọi phép thử về độ bền. Vấn đề nằm ở cách chúng có thể dao động, và @fig:rsn-opening cho thấy mỗi cây cầu đã chuyển động ra sao.

Câu hỏi của chương này là: vì sao cầu Tacoma Narrows và cầu Thiên niên kỉ chuyển động?

Trong @sec:rsn-bridges, ta xem hai cây cầu đã làm gì và các tần số đã được đo. Trong @sec:rsn-driven, ta đẩy dao động tử tắt dần của Chương 2 bằng một lực biến thiên tuần hoàn với tần số do ta chọn, và giải phương trình mới bằng một số phức duy nhất, biên độ phức. Trong @sec:rsn-response, ta theo dõi độ lớn của chuyển động và độ trễ của nó so với lực khi tần số của lực quét qua tần số riêng, và tìm ra đáp ứng lớn gọi là cộng hưởng. Trong @sec:rsn-power, ta tìm công suất mà lực truyền cho vật, và chứng tỏ rằng độ rộng của cộng hưởng chỉ do sự tắt dần quyết định: $\Delta\omega = \omega_0/Q$. Trong @sec:rsn-transients, ta bật lực lên và xem chuyển động lớn dần, và thấy rằng một cộng hưởng nhọn cũng là một cộng hưởng chậm. Sau đó chương dùng các kết quả này cho máy đo địa chấn, đồng hồ, máy giặt và nhà cao tầng, rồi quay lại với hai cây cầu. Ở cuối chương, bạn đo cộng hưởng của một chiếc li thủy tinh bằng hai chiếc điện thoại, và chương sửa lại năm quan niệm sai về cộng hưởng.

## Mục tiêu

- Viết phương trình của một dao động tử tắt dần chịu một lực $F_0\cos\omega t$, và giải nó bằng biên độ phức.
- Tách chuyển động thành quá trình quá độ, phần tắt đi, và trạng thái ổn định, phần giữ tần số của lực.
- Vẽ biên độ và độ trễ pha của trạng thái ổn định theo tần số của lực, và giải thích từng vùng trong ba vùng của nó bằng cách chỉ ra lực nào cân bằng với lực cưỡng bức.
- Tính công suất trung bình mà lực truyền cho vật, và chứng tỏ rằng độ rộng toàn phần của cộng hưởng ở nửa công suất là $\Delta\omega = \gamma = \omega_0/Q$.
- Tìm thời gian mà một dao động tử cưỡng bức cần để đạt trạng thái ổn định, và liên hệ nó với độ rộng cộng hưởng của nó.
- Giải thích sự cách li dao động và bộ giảm chấn khối lượng điều hưởng.
- Đo đường cong cộng hưởng của một chiếc li thủy tinh hay một cái chai bằng hai chiếc điện thoại, và tìm $Q$ của nó bằng hai cách.

## Kiến thức cần có

Bạn cần dao động tử tắt dần của Chương 2: phương trình $\ddot{x} + \gamma\dot{x} + \omega_0^2x = 0$ (@eq:dmp-standard), chuyển động tắt dần yếu của nó (@eq:dmp-underdamped), hệ số tắt dần $\gamma$ và hệ số phẩm chất $Q = \omega_0/\gamma$ (@eq:dmp-q). Từ Chương 1, bạn cần hàm mũ phức $e^{i\theta} = \cos\theta + i\sin\theta$ và pha của một dao động. Nếu bạn đã đọc E1, Chương 11, bạn đã gặp cùng phần toán này trong một mạch điện: mạch RLC có nguồn xoay chiều chính là dao động tử của chương này, với điện tích thay cho vị trí. Phần toán cần dùng là phương trình vi phân tuyến tính có số hạng lực, nghiệm riêng và nghiệm tổng quát của nó, math3:N4, và số phức, math3:S23.

## Bạn đã sẵn sàng chưa?

::: check chk:rsn-ready
1. Một dao động tử có $\omega_0 = \qty{20}{rad/s}$ và $\gamma = \qty{0.50}{1/s}$. Tìm $Q$, và thời gian để biên độ dao động tự do của nó giảm đi $e$ lần.
2. Viết $3 + 4i$ dưới dạng $re^{i\theta}$. Tìm $r$ và $\theta$.
3. Chứng tỏ rằng $\operatorname{Re}\left(2e^{-i\pi/2}e^{i\omega t}\right) = 2\sin\omega t$.
4. Một lực $F = F_0\cos\omega t$ đẩy một vật có vận tốc $v = v_0\cos(\omega t - \varphi)$. Giá trị trung bình của $Fv$ trong một chu kì là bao nhiêu? Dùng $\langle\cos^2\rangle = \tfrac12$ và $\langle\cos\sin\rangle = 0$.
:::

Đáp án nằm trong phần lời giải ở cuối chương.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Bạn đẩy một đứa trẻ trên xích đu cứ mỗi lần đưa một cái, vào đúng lúc. Nếu hoàn toàn không có ma sát, xích đu sẽ đưa mạnh đến đâu? Nếu có ma sát thì sao?
2. Bạn lắc đầu trên của một lò xo mềm có treo một vật ở đầu dưới, lúc đầu chậm rồi nhanh dần. Ở tần số cao, vật chuyển động cùng chiều với tay bạn, ngược chiều, hay gần như không chuyển động?
3. Đáp ứng lớn nhất có luôn xảy ra đúng ở tần số riêng không?
4. Một chiếc li rượu thủy tinh ngân một giây sau khi gõ, còn một chiếc cốc nhựa rẻ tiền chỉ ngân một phần nhỏ của giây. Chiếc nào dễ làm ngân lên bằng một âm đơn hơn, và chiếc nào đáp lại một dải âm rộng hơn?
