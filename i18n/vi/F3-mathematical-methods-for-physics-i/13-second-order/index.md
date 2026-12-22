---
title: Phương trình tuyến tính cấp hai
source: content/F3-mathematical-methods-for-physics-i/13-second-order/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy xoay núm của một chiếc radio và hết đài này tới đài khác vang lên, mỗi đài rõ ràng trong khi các đài lân cận, cách vài kilohertz, vẫn im lặng. Mọi đài cùng lúc tới ăng-ten, như một tổng của các sóng ở nhiều tần số. Bên trong radio, một cuộn dây và một tụ điện tạo thành một mạch đáp lại mạnh ở một tần số và yếu ở các tần số khác (@fig:sod-opening). Xoay núm làm thay đổi tụ điện, và tần số mà mạch đáp lại trượt dọc theo dải.

::: figure fig:sod-opening {fig=f3-13-opening width=1}
Công suất mà một mạch cộng hưởng với $Q = 50$, chỉnh ở \qty{1000}{kHz}, nhận từ các đài có cường độ bằng nhau cách nhau \qty{10}{kHz} (các vạch đứng), tính theo đơn vị đỉnh của nó, theo tần số. Đài ở \qty{1000}{kHz} vào với toàn bộ công suất, hai đài lân cận với khoảng một nửa và các đài cách \qty{30}{kHz} với khoảng một phần mười. Đường cong là đường cong cộng hưởng của @eq:sod-power.
:::

Mạch tuân theo một phương trình nối điện tích với đạo hàm cấp một và cấp hai của nó, cùng phương trình với một vật nặng trên một lò xo có giảm chấn. Một phương trình tuyến tính cấp hai với hệ số hằng mô tả sự nảy của một chiếc ô tô, dao động của một con lắc ở góc nhỏ, tiếng ngân của một chiếc cốc thủy tinh bị gõ và sự đung đưa của một cây cầu đi bộ. Trong mỗi trường hợp hệ có một tần số riêng và một tốc độ tắt dần của dao động, và khi bị kích thích nó đáp lại mạnh nhất ở gần tần số riêng của nó.

Chương này giải phương trình đó. Một phỏng đoán dạng hàm mũ biến nó thành một phương trình bậc hai, mà các nghiệm cho ba loại chuyển động tự do: một dao động tắt dần, một sự trở về chậm không dao động, và trường hợp tới hạn ở giữa. Một lực kích thích thêm một phần ở lại, trạng thái dừng, vào một phần tắt đi, quá trình chuyển tiếp, và số phức tìm trạng thái dừng bằng một phép chia. Đường cong cộng hưởng cho thấy trạng thái dừng phụ thuộc vào tần số kích thích thế nào, và độ rộng của nó do cùng một số $Q$ đếm số dao động của một sự tắt dần tự do quyết định. Phép chồng chất cộng các đáp ứng với nhiều lực kích thích, đó là cách radio tách các đài, và chương nói nó không còn đúng ở đâu. Bài thực hành làm một mạch thật ngân lên với một Arduino và khớp tốc độ tắt dần cùng tần số của nó (@lab:sod-rc-rlc).

Math 3.0 cho các chứng minh. Phương trình tuyến tính với hệ số hằng có trong math3:N4, Chương 2, với sự tồn tại và duy nhất trong Chương 3; phương trình vi phân nói chung bắt đầu trong math3:N1, Chương 17; và chuỗi của hàm mũ phức có trong math3:N1, Chương 16. Ở đây mỗi phương pháp bắt đầu từ một lò xo hay một mạch điện và kết thúc bằng một con số mà bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- giải một phương trình tuyến tính với hệ số hằng qua phương trình đặc trưng của nó, với nghiệm thực, nghiệm kép và nghiệm phức, và xác định hai hằng số từ hai giá trị ban đầu;
- dùng ba trường hợp của dao động tử tắt dần, và đọc tốc độ tắt dần, tần số riêng và $Q$ từ một sự tắt dần đo được;
- giải dao động tử cưỡng bức bằng một biên độ phức, và tách quá trình chuyển tiếp khỏi trạng thái dừng;
- vẽ và đọc một đường cong cộng hưởng: đỉnh của nó, độ rộng ở nửa công suất và pha của nó;
- dùng phép chồng chất cho nhiều lực kích thích, và nói khi nào nó không còn đúng;
- nạp một mạch RC và làm ngân một mạch RLC với một Arduino, và khớp hằng số thời gian, tốc độ tắt dần và tần số.

## Bạn đã sẵn sàng chưa?

Chương này dùng số phức của Chương 1, đạo hàm của Chương 2 và các phương trình tuyến tính cấp một của Chương 12. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:sod-ready
1. Viết $e^{(-1 + 2i)t}$ thành một hàm mũ thực nhân với một cosin cộng $i$ nhân với một sin. (@eq:vec-euler)
2. Tìm môđun và acgumen của $3 + 4i$, và của $1/(3 + 4i)$. (@eq:vec-polar)
3. Viết $3\cos\omega t + 4\sin\omega t$ thành một cosin duy nhất $X\cos(\omega t - \varphi)$. (@ex:vec-one-cosine)
4. Lấy đạo hàm hai lần của $x = t\,e^{-2t}$. (@sec:ser-rates)
5. Giải $\dot y + 2y = 6$ với $y(0) = 0$. (@sec:fod-linear)
:::

## Dự đoán

::: figure fig:sod-predict {fig=f3-13-predict width=0.8}
Một vật trên một lò xo với tần số góc riêng \qty{20}{s^{-1}}, được kích thích từ trạng thái nghỉ bởi một lực ở \qty{16}{s^{-1}} (phía trên). Chuyển động trong nửa giây đầu của nó được vẽ bên dưới; phần còn lại bị che. Sau năm giây nó dao động với tần số góc nào?
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:sod-predict. Vật sẽ dao động ở \qty{20}{s^{-1}} riêng của nó, ở \qty{16}{s^{-1}} của lực kích thích, hay ở một hỗn hợp của hai tần số, và dao động của nó sẽ lớn hơn hay nhỏ hơn độ giãn mà một lực không đổi cùng độ lớn gây ra? @sec:sod-driven cho câu trả lời, và @exr:sod-predict-check yêu cầu bạn tính nó.
