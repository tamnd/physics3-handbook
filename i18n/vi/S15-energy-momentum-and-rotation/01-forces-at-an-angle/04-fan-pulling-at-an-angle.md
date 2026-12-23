---
title: Kéo xiên góc
source: content/S15-energy-momentum-and-rotation/01-forces-at-an-angle/04-fan-pulling-at-an-angle.md
source_hash: "54d84def"
translator: agent
reviewed_by: ""
---

Vì sao người ta kéo xe trượt tuyết với sợi dây chếch lên, chứ không kéo dọc theo mặt tuyết? Dây chếch lên cho lực kéo về phía trước nhỏ hơn, như @ex:fan-pull đã cho thấy. Nhưng thành phần hướng lên của nó gánh một phần trọng lượng, nên mặt tuyết đẩy lên ít hơn, và lực ma sát cũng giảm. Mục này tìm xem tác dụng nào thắng, bằng các thành phần ở @sec:fan-components và lực ma sát ở @sec:frc-friction.

## Các lực tác dụng lên xe trượt tuyết được kéo

Em bé ngồi trên xe trượt tuyết, và một người bạn kéo xe đi trên mặt tuyết phẳng, @fig:fan-sledge-fbd. Sợi dây hợp với mặt tuyết góc $\theta$. Xem xe trượt tuyết và em bé như một vật. Bốn lực tác dụng lên vật này. Trọng lượng $F_g$ hướng xuống, còn phản lực pháp tuyến $F_N$ của mặt tuyết hướng lên. Lực ma sát trượt $F_{f,k}$ hướng về phía sau dọc theo mặt tuyết, còn lực căng $F_T$ của dây hướng dọc theo sợi dây.

::: figure fig:fan-sledge-fbd {fig=s15-01-sledge-fbd width=1}
(a) Xe trượt tuyết được kéo trên mặt tuyết phẳng bằng sợi dây nghiêng \qty{30}{°}. (b) Giản đồ lực của xe trượt tuyết và em bé, các lực vẽ theo tỉ lệ cho @ex:fan-sledge. Các mũi tên nét đứt là các thành phần của lực căng: chúng thay thế lực căng trong các tổng, chứ không phải là hai lực nữa. Hãy nhìn phản lực pháp tuyến: nó ngắn hơn trọng lượng.
:::

Chọn $x$ hướng về phía trước dọc theo mặt tuyết và $y$ hướng lên. Chỉ có lực căng là xiên góc, nên chỉ lực căng cần tách thành phần. Theo @eq:fan-components, sợi dây kéo về phía trước với $F_T\cos\theta$ và kéo lên với $F_T\sin\theta$. Xe trượt tuyết không nhấc lên, cũng không lún vào tuyết, nên các lực hướng lên và hướng xuống cân bằng nhau, như ở @eq:fan-balance:
$$ F_N + F_T\sin\theta - F_g = 0 , \qquad F_N = F_g - F_T\sin\theta . $$ {#eq:fan-pull-normal}

Sợi dây gánh một phần trọng lượng, nên mặt tuyết đẩy lên với lực nhỏ hơn trọng lượng. Lực ma sát là $F_{f,k} = \mu_k F_N$ (@eq:frc-kinetic), nên nó cũng giảm. Hợp lực hướng về phía trước là
$$ F_\text{net} = F_T\cos\theta - \mu_k\,(F_g - F_T\sin\theta) . $$ {#eq:fan-pull-net}

Quy tắc này đúng khi xe trượt tuyết trượt về phía trước và vẫn nằm trên mặt tuyết, tức là khi $F_T\sin\theta$ nhỏ hơn $F_g$. Góc lớn hơn làm số hạng thứ nhất nhỏ đi và lực ma sát nhỏ đi, nên hai tác dụng chống lại nhau.

::: example ex:fan-sledge (Góc tốt nhất cho dây kéo xe trượt tuyết)
Xe trượt tuyết và em bé có tổng khối lượng \qty{25}{kg}. Sợi dây kéo với lực \qty{120}{N}, và giữa thanh trượt và mặt tuyết có $\mu_k = 0{,}10$. (a) Tìm hợp lực hướng về phía trước và gia tốc khi dây nghiêng \qty{30}{°}. (b) So sánh các góc \qty{0}{°}, \qty{15}{°}, \qty{30}{°} và \qty{45}{°}, và tìm góc tốt nhất.

Dữ kiện: $m = \qty{25}{kg}$; $F_T = \qty{120}{N}$; $\mu_k = 0{,}10$; $\theta = \qty{30}{°}$; $g = \const{g}$.

Ước lượng: trọng lượng khoảng \qty{250}{N}, nên lực ma sát khi dây nằm ngang khoảng \qty{25}{N}. Khi đó hợp lực gần \qty{95}{N}, và độ nghiêng \qty{30}{°} sẽ làm nó thay đổi vài niutơn.

*Một vật:* xe trượt tuyết và em bé.

*Các lực tác dụng lên nó:* trọng lượng, phản lực pháp tuyến, lực ma sát trượt và lực căng, @fig:fan-sledge-fbd.

*Tổng và giải:* trọng lượng là
$$ F_g = m g = \qty{245.25}{N} . $$
Theo @eq:fan-pull-normal, mặt tuyết đẩy lên với lực
$$ F_N = F_g - F_T\sin\theta = \qty{185.25}{N} , $$
nên lực ma sát là
$$ F_{f,k} = \mu_k F_N = \qty{18.5}{N} . $$
Hợp lực hướng về phía trước và gia tốc là
$$ F_\text{net} = F_T\cos\theta - F_{f,k} = \qty{85.40}{N} \approx \qty{85.4}{N} , \qquad a = \frac{F_\text{net}}{m} = \qty{3.416}{m/s^2} \approx \qty{3.42}{m/s^2} . $$

(b) Lặp lại các bước ấy ở mỗi góc, ta được bảng dưới đây. Các lực tính bằng niutơn.

| $\theta$ | $F_T\cos\theta$ | $F_T\sin\theta$ | $F_N$ | $F_{f,k}$ | $F_\text{net}$ |
| --- | --- | --- | --- | --- | --- |
| \qty{0}{°} | 120,0 | 0,0 | 245,3 | 24,5 | 95,5 |
| \qty{15}{°} | 115,9 | 31,1 | 214,2 | 21,4 | 94,5 |
| \qty{30}{°} | 103,9 | 60,0 | 185,3 | 18,5 | 85,4 |
| \qty{45}{°} | 84,9 | 84,9 | 160,4 | 16,0 | 68,8 |

Hợp lực lớn nhất ở một góc nhỏ, giữa \qty{0}{°} và \qty{15}{°}. Bảng chi tiết hơn từ \qty{0}{°} đến \qty{12}{°}, mỗi bước \qty{2}{°}, cho 95,5; 95,8; 96,0; 96,1; 96,0; 95,7 và 95,3 niutơn, @fig:fan-sledge-net. Góc tốt nhất nằm gần \qty{6}{°}, và hợp lực ở đó là \qty{96.1}{N}.

Đơn vị: $\mu_k$ không có đơn vị, nên mỗi số hạng của @eq:fan-pull-net tính bằng niutơn.

Kiểm tra: ở \qty{0}{°}, sợi dây không gánh phần nào của trọng lượng, và @eq:fan-pull-net cho $\qty{120}{N} - 0{,}10 \times \qty{245.25}{N} = \qty{95.5}{N}$, đúng hàng thứ nhất của bảng. Ở \qty{30}{°}, lực kéo về phía trước giảm \qty{16.1}{N}, nhưng lực ma sát chỉ giảm \qty{6.0}{N}.
:::

::: figure fig:fan-sledge-net {fig=s15-01-sledge-net width=1}
Hợp lực hướng về phía trước tác dụng lên xe trượt tuyết ở @ex:fan-sledge theo góc của sợi dây. (a) Từ \qty{0}{°} đến \qty{60}{°}, với bốn góc của bảng là các chấm. (b) Đỉnh của đường cong từ \qty{0}{°} đến \qty{12}{°}, với các chấm của bảng chi tiết. Hãy nhìn thang đo của (b): góc tốt nhất chỉ được thêm chưa tới \qty{1}{N}.
:::

## Điều quyết định góc tốt nhất

Tìm theo từng bước một phần mười độ, góc tốt nhất là \qty{5.7}{°}. Đây là góc có tang bằng 0,10, đúng giá trị của $\mu_k$. Góc tốt nhất luôn có $\tan\theta = \mu_k$, nhưng để chứng minh điều này cần nhiều toán hơn chương này dùng. Trên tuyết, với $\mu_k$ nhỏ, phần được thêm nhỏ: \qty{0.6}{N}, chưa tới 1 % hợp lực. Trên sàn nhám, phần được thêm lớn hơn. Với $\mu_k = 0{,}5$, cùng lực \qty{120}{N} dọc theo sàn không giữ được xe trượt tiếp, vì lực ma sát sẽ là \qty{123}{N}. Nghiêng dây khoảng \qty{27}{°}, nơi $\tan\theta = 0{,}5$, cùng lực kéo ấy cho hợp lực hướng về phía trước khoảng \qty{11.5}{N}.

Dây quá dốc làm phí lực kéo. Ở \qty{45}{°}, lực kéo về phía trước đã giảm xuống \qty{84.9}{N}, và ở \qty{90}{°} nó bằng không. Lực kéo lên không bao giờ nhấc nổi xe trượt tuyết này, vì $F_T\sin\theta$ lớn nhất là \qty{120}{N}, nhỏ hơn trọng lượng. Lực kéo dốc lớn hơn trọng lượng sẽ nhấc xe khỏi mặt tuyết, và khi đó @eq:fan-pull-normal không còn đúng.

::: check chk:fan-pulling-at-an-angle
1. Sợi dây kéo cái hộp với lực \qty{50}{N}, hợp với sàn nằm ngang góc \qty{20}{°}. Tìm thành phần hướng về phía trước và thành phần hướng lên của lực kéo.
2. Cái hộp ở câu 1 có trọng lượng \qty{200}{N}. Tìm phản lực pháp tuyến của sàn.
3. Vì sao sợi dây chếch lên làm giảm lực ma sát tác dụng lên xe trượt tuyết đang trượt?
4. Với $\mu_k = 0{,}10$, dây nghiêng \qty{45}{°} cho hợp lực nhỏ hơn dây nghiêng \qty{15}{°}. Số hạng nào của @eq:fan-pull-net gây ra điều này?
5. Với giá trị nào của $\mu_k$ thì góc tốt nhất của sợi dây là \qty{45}{°}?
:::
