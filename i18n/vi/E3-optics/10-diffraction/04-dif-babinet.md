---
title: Sợi tóc và lỗ
source: content/E3-optics/10-diffraction/04-dif-babinet.md
source_hash: "224c2e41"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương đặt một sợi tóc vào chùm sáng laser. Sợi tóc không phải là lỗ. Nó chặn ánh sáng, vậy mà các đốm sáng mà nó tạo ra trông giống các vân của một khe. @sec:dif-slit đã tìm các vân đó cho khe có độ rộng $a$, với các điểm không tại $a\sin\theta = m\lambda$. Sợi tóc dày \qty{70}{\micro m} có các khoảng tối đúng ở chỗ khe rộng \qty{70}{\micro m} có điểm không. Phải chăng đó là tình cờ? Jacques Babinet trả lời câu hỏi này năm 1837, trong một bài báo về các vành màu quanh Mặt Trăng [@babinet1837]. Mục này trình bày câu trả lời của ông, và dùng nó để đo một sợi tóc.

## Hai màn chắn khớp vào nhau

Cắt một khe có độ rộng $a$ trên một tấm bìa lớn. Lấy thêm một dải bìa có cùng độ rộng, và đặt dải bìa vào chùm sáng mà không có bìa bao quanh. Dải bìa chặn ánh sáng ở chỗ khe cho ánh sáng đi qua, và cho ánh sáng đi qua ở mọi chỗ khác. Hai màn chắn như vậy ghép lại thành một màn chắn trọn vẹn, không có khe hở nào. Chúng được gọi là các màn chắn bù (@fig:dif-babinet (a)).

Tổng trong @eq:dif-huygens-fresnel chạy trên phần để hở của màn chắn. Gọi trường tại điểm $P$ sau khe là $E_1$, và trường sau dải bìa là $E_2$. Phần để hở của hai màn chắn gộp lại thành toàn bộ mặt phẳng. Nên hai tổng gộp lại thành tổng trên toàn mặt phẳng. Đó là trường $E_\mathrm{f}$ của ánh sáng khi không có màn chắn nào:
$$ E_1 + E_2 = E_\mathrm{f} . $$ {#eq:dif-babinet}
Một vật cản và một lỗ cùng hình dạng cho hai ảnh nhiễu xạ. Cộng trường với trường, chúng cho lại ánh sáng khi không có màn chắn. Quy tắc này là **nguyên lí Babinet**. Nguyên lí suy ra từ cách Fresnel chọn trường trong lỗ, và đúng ở mọi chỗ mà lựa chọn đó đúng.

## Sợi tóc như một khe

Khi không có màn chắn, ánh sáng của bút laser là một chùm sáng hẹp. Trên bức tường cách \qty{2.0}{m}, chùm sáng tạo một vết sáng rộng vài milimét. Ở mọi chỗ ngoài vết sáng này, $E_\mathrm{f}$ gần bằng không. Ở đó @eq:dif-babinet cho $E_2 = -E_1$. Hai trường ngược hướng nhau, nhưng bình phương của chúng bằng nhau. Vậy ngoài vết sáng của chùm sáng đi thẳng, sợi tóc cho cùng ảnh nhiễu xạ với khe có cùng độ rộng (@fig:dif-babinet (b)).

Do đó các điểm không của sợi tóc nằm ở chỗ @eq:dif-slit-zeros đặt các điểm không của khe, tại $a\sin\theta = m\lambda$ với $m = \pm 1, \pm 2, \ldots$. Trên bức tường ở khoảng cách $L$, các góc nhỏ. Điểm không bậc $m$ nằm ở độ cao
$$ y_m = \frac{m\lambda L}{a} $$ {#eq:dif-hair-zeros}
tính từ tâm. Các khoảng tối cách đều nhau một khoảng $\lambda L/a$, cho tới tận ngoài xa. Với sợi tóc của @fig:dif-opening, khoảng này là $\qty{650e-9}{m} \times \qty{2.0}{m}/\qty{70e-6}{m} = \qty{18.6}{mm}$.

::: figure fig:dif-babinet {fig=e3-10-babinet width=1}
Nguyên lí Babinet, tính cho chùm sáng đỏ \qty{650}{nm}, rộng \qty{1.5}{mm}. (a) Khe rộng \qty{70}{\micro m} và sợi tóc dày \qty{70}{\micro m} là hai màn chắn bù: ghép lại, chúng chặn toàn bộ chùm sáng. (b) Độ rọi năng lượng trên bức tường cách \qty{2.0}{m}, so với tâm của chùm sáng không bị chắn, theo độ cao $y$, trên thang logarit. Khe (nét liền) và sợi tóc (nét đứt) cho cùng các vân và cùng các điểm không. Chúng chỉ khác nhau ở giữa, nơi sợi tóc để chùm sáng đi thẳng đi qua.
:::

## Chùm sáng đi thẳng

Ở giữa, hai ảnh nhiễu xạ khác nhau. Khe chỉ cho đi qua phần ánh sáng rơi vào nó. Sợi tóc cho đi qua gần như cả chùm sáng. Sợi tóc dày \qty{70}{\micro m} chặn $0{,}070/1{,}5 = 4{,}7$ phần trăm của chùm sáng rộng \qty{1.5}{mm}. Phần còn lại đi thẳng và tạo một vết sáng chói, che mất vân sáng giữa của sợi tóc. Nên khoảng tối đầu tiên thấy được bên cạnh vết sáng là điểm không bậc 1. Vết sáng quá chói để nhìn lâu, và làm lóa mắt ở vùng gần nó. Một mẩu băng dính đen nhỏ dán trên tấm kính trước bức tường chặn chùm sáng đi thẳng. Mẩu băng dính để lại các vân ở hai bên. Mẩu băng dính này được gọi là vật chặn chùm sáng.

Sợi tóc gửi vào các vân một lượng ánh sáng đúng bằng lượng nó chặn lại. Khe cho đi qua đúng 4,7 phần trăm đó, và trải phần ấy ra thành cùng các vân. Vì vậy các vân của sợi tóc yếu, và phòng tối giúp nhìn thấy chúng. Các vân cũng cần chùm sáng rộng hơn sợi tóc nhiều. Như vậy ánh sáng tại sợi tóc mới như nhau trên khắp bề dày sợi tóc.

::: example ex:dif-hair-zeros (Độ rộng của sợi tóc từ các điểm không)
Một sợi tóc được dán ngang qua chùm sáng của bút laser đỏ \qty{650}{nm}. Trên bức tường cách \qty{2.00}{m}, khoảng tối thứ năm bên trái và khoảng tối thứ năm bên phải cách nhau \qty{178}{mm}. Tìm độ rộng của sợi tóc.

*Ước lượng.* Các khoảng tối cách nhau khoảng $\qty{178}{mm}/10 = \qty{17.8}{mm}$. Khoảng này nhỏ hơn một chút so với \qty{18.6}{mm} của sợi tóc dày \qty{70}{\micro m}. Vậy sợi tóc này dày hơn một chút, gần \qty{73}{\micro m}.

*Lời giải.* Hai khoảng tối bậc 5 nằm ở $y_5$ và $-y_5$, nên chúng cách nhau $2y_5$. Theo @eq:dif-hair-zeros, $2y_5 = 10\lambda L/a$. Giải ra độ rộng:
$$ a = \frac{10\lambda L}{2y_5} = \frac{10 \times 650 \times 10^{-9}\,\mathrm{m} \times 2.00\,\mathrm{m}}{0.178\,\mathrm{m}} = \qty{73.0}{\micro m} . $$

*Kiểm tra.* Kết quả gần với ước lượng, và là độ rộng thường gặp của tóc trên đầu. Khoảng cách giữa hai khoảng tối ở hai bên không cần đến tâm, chỗ bị chùm sáng đi thẳng che mất. Góc của khoảng tối thứ năm là $0{,}089/2{,}00 = 0{,}045$ rad. Nên $\sin\theta$ và $\tan\theta$ chỉ chênh nhau 0,1 phần trăm.
:::

Cùng quy tắc này đo được mọi vật mảnh mà chùm sáng có thể vượt qua: sợi dây, sợi vải, sợi tơ nhện. Vật càng mảnh thì ảnh nhiễu xạ càng rộng. Bài thực hành ở @sec:dif-hair-lab dùng mười khoảng tối mỗi bên, và tìm độ rộng cùng với độ bất định.

::: check chk:dif-babinet
1. Một đĩa và một lỗ tròn có cùng đường kính là hai màn chắn bù. Trên bức tường ở xa, ảnh nhiễu xạ của chúng khác nhau ở đâu?
2. Một sợi dây mảnh trong chùm sáng đỏ \qty{650}{nm} cho các khoảng tối cách nhau \qty{6.5}{mm} trên bức tường cách \qty{2.0}{m}. Tìm độ dày của sợi dây.
3. Vì sao nên đo khoảng cách giữa hai khoảng tối bậc $m$ ở hai bên, thay vì đo độ cao của một khoảng tối so với tâm?
:::
