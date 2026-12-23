---
title: Phương trình tuyến tính cấp hai
source: content/F3-mathematical-methods-for-physics-i/13-second-order/index.md
source_hash: "b737d0e0"
translator: agent
reviewed_by: ""
---

Hãy xoay núm dò của một chiếc radio cũ: hết đài này tới đài khác hiện lên rồi nhỏ dần. Tất cả các đài cùng lúc tới ăng-ten, thành một tổng của các sóng có nhiều tần số khác nhau. Bạn nghe được riêng một đài, vì trong radio có một cuộn dây và một tụ điện tạo thành mạch đáp ứng mạnh với một tần số và yếu với các tần số khác (@fig:sod-opening). Núm xoay làm thay đổi tụ điện, và tần số mà mạch đáp ứng cũng đổi theo.

::: figure fig:sod-opening {fig=f3-13-opening width=1}
Công suất mà một mạch cộng hưởng có $Q = 50$, chỉnh ở \qty{1000}{kHz}, nhận từ các đài mạnh như nhau và cách nhau \qty{10}{kHz} (các vạch đứng), vẽ theo tần số và tính theo đơn vị giá trị đỉnh. Đài ở \qty{1000}{kHz} được thu với toàn bộ công suất, hai đài bên cạnh với khoảng một nửa, còn các đài cách \qty{30}{kHz} với khoảng một phần mười. Đường cong là đường cong cộng hưởng của @eq:sod-power.
:::

Điện tích trong mạch này tuân theo một phương trình chứa chính điện tích đó, đạo hàm cấp một và đạo hàm cấp hai. Một vật nặng gắn vào lò xo và bộ cản cũng tuân theo phương trình ấy. Chiếc ô tô nảy lên khi qua gờ, con lắc dao động góc nhỏ, chiếc cốc thủy tinh ngân lên khi bị gõ, cây cầu đi bộ lắc lư cũng vậy. Mỗi hệ có một tần số riêng và một tốc độ tắt dần. Khi bị cưỡng bức, hệ đáp ứng mạnh nhất ở gần tần số riêng.

Chương này giải phương trình ấy một lần cho tất cả. Ta đoán nghiệm là một hàm mũ, và phương trình vi phân trở thành phương trình bậc hai. Các nghiệm của phương trình bậc hai cho ba loại chuyển động tự do: dao động tắt dần, trở về từ từ mà không dao động, và trường hợp tới hạn ở giữa. Lực cưỡng bức thêm vào một phần nữa. Chuyển động tự do tắt đi, nên gọi là phần chuyển tiếp; phần ở lại là trạng thái ổn định. Số phức tìm ra trạng thái ổn định chỉ bằng một phép chia. Sau đó đường cong cộng hưởng cho thấy trạng thái này phụ thuộc vào tần số cưỡng bức ra sao. Cùng một số $Q$ quyết định cả độ rộng của đường cong lẫn số dao động trước khi tắt. Nhiều lực cưỡng bức cùng lúc cũng không khó hơn, vì các đáp ứng cộng lại với nhau. Nhờ vậy radio tách được các đài, và bạn cũng sẽ thấy khi nào điều này không còn đúng. Trong bài thực hành, bạn làm một mạch thật ngân lên bằng Arduino rồi khớp tốc độ tắt dần và tần số (@lab:sod-rc-rlc).

Các chứng minh có trong Math 3.0. Phương trình tuyến tính hệ số hằng nằm ở math3:N4, Chương 2; Chương 3 của tập đó chứng minh nghiệm tồn tại và duy nhất. Phương trình vi phân nói chung bắt đầu ở math3:N1, Chương 17, và chuỗi của hàm mũ phức ở math3:N1, Chương 16. Trong chương này, mỗi phương pháp bắt đầu từ một lò xo hay một mạch điện và kết thúc bằng một con số mà bạn kiểm tra được.

## Mục tiêu

Sau chương này bạn có thể:

- giải phương trình tuyến tính hệ số hằng qua phương trình đặc trưng, với nghiệm thực, nghiệm kép và nghiệm phức, và xác định hai hằng số từ hai giá trị ban đầu;
- phân biệt ba trường hợp của dao động tử có cản, và tìm tốc độ tắt dần, tần số riêng và $Q$ từ một bản ghi dao động tắt dần;
- giải dao động tử cưỡng bức bằng biên độ phức, và tách phần chuyển tiếp khỏi trạng thái ổn định;
- vẽ và đọc đường cong cộng hưởng: đỉnh, độ rộng tại nửa công suất và pha;
- dùng nguyên lí chồng chất cho nhiều lực cưỡng bức, và nói khi nào nó không còn đúng;
- nạp một mạch RC và làm một mạch RLC ngân lên bằng Arduino, rồi khớp hằng số thời gian, tốc độ tắt dần và tần số.

## Bạn đã sẵn sàng chưa?

Chương này dùng số phức của Chương 1, đạo hàm của Chương 2 và các phương trình tuyến tính cấp một của Chương 12. Hãy thử các câu hỏi. Nếu bạn trả lời sai câu nào, hãy đọc lại phần ghi ở cuối câu đó.

::: check chk:sod-ready
1. Viết $e^{(-1 + 2i)t}$ thành một hàm mũ thực nhân với tổng của một côsin và $i$ lần một sin. (@eq:vec-euler)
2. Tìm môđun và acgumen của $3 + 4i$, và của $1/(3 + 4i)$. (@eq:vec-polar)
3. Viết $3\cos\omega t + 4\sin\omega t$ thành một côsin duy nhất $X\cos(\omega t - \varphi)$. (@ex:vec-one-cosine)
4. Lấy đạo hàm hai lần của $x = t\,e^{-2t}$. (@sec:ser-rates)
5. Giải $\dot y + 2y = 6$ với $y(0) = 0$. (@sec:fod-linear)
:::

## Dự đoán

::: figure fig:sod-predict {fig=f3-13-predict width=0.8}
Một vật gắn vào lò xo, có tần số góc riêng \qty{20}{s^{-1}}, đang đứng yên thì chịu một lực cưỡng bức ở \qty{16}{s^{-1}} (phía trên). Bên dưới là chuyển động trong nửa giây đầu; phần còn lại bị che. Sau năm giây nó dao động với tần số góc nào?
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi sau về @fig:sod-predict. Vật sẽ dao động ở tần số riêng \qty{20}{s^{-1}}, ở \qty{16}{s^{-1}} của lực cưỡng bức, hay ở cả hai tần số trộn lẫn? Một lực không đổi có cùng độ lớn sẽ kéo lò xo giãn ra một đoạn nào đó. Hãy đoán thêm xem biên độ dao động lớn hơn hay nhỏ hơn độ giãn ấy. @sec:sod-driven cho câu trả lời, và @exr:sod-predict-check yêu cầu bạn tính nó.
