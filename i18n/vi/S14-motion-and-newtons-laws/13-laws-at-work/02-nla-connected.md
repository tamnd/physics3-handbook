---
title: Các vật chuyển động cùng nhau
source: content/S14-motion-and-newtons-laws/13-laws-at-work/02-nla-connected.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Đoàn tàu đồ chơi, ô tô kéo rơ moóc và hai chai trên cùng một sợi dây có một điểm chung. Liên kết giữa các vật làm chúng chuyển động cùng nhau. Mục này trình bày cách xét những vật như vậy bằng phương pháp của @sec:nla-method, từng vật một hoặc tất cả như một vật.

## Một hệ hay nhiều hệ

Các vật tạo thành **hệ vật liên kết** khi một liên kết làm chúng chuyển động cùng nhau, với gia tốc cùng độ lớn. Liên kết có thể là sợi dây luôn căng, thanh cứng, hay lực đẩy giữa hai mặt luôn tiếp xúc với nhau. Liên kết tác dụng lực lên các vật, và các lực này thường là điều bạn muốn biết.

Bạn có thể chọn hệ theo hai cách, như ở @sec:trd-systems. Nếu lấy tất cả các vật làm một hệ, các lực giữa chúng là nội lực, nên chúng triệt tiêu nhau. Khi đó định luật 2 Newton cho cả hệ cho gia tốc trong một dòng (@eq:trd-system). Nếu xét riêng từng vật, lực của liên kết lên vật đó trở thành ngoại lực. Khi đó định luật 2 Newton cho vật đó cho lực của liên kết. Cách làm tốt là dùng cả hai: cả hệ để tìm gia tốc, và một vật cho mỗi lực của liên kết.

## Đoàn ba xe đẩy

::: example ex:nla-train (Đoàn ba xe đẩy)
Ba xe đẩy đứng thành hàng trên đường ray nhẵn nằm ngang, @fig:nla-train. Tính từ phía trước, khối lượng của các toa là $m_1 = \qty{1.0}{kg}$, $m_2 = \qty{1.5}{kg}$ và $m_3 = \qty{1.5}{kg}$. Các sợi dây nhẹ không giãn nối các toa, và sợi dây buộc vào toa đầu kéo về phía trước với $F = \qty{12}{N}$. Tìm gia tốc và lực kéo của mỗi sợi dây giữa các toa.

Dữ kiện: $m_1$, $m_2$, $m_3$ và $F$ như trên. Đường ray nhẵn và nằm ngang, các dây nhẹ, và lực cản của không khí quá nhỏ, có thể bỏ qua. Gọi lực kéo của sợi dây phía sau toa đầu là $F_{T1}$, và lực kéo của sợi dây phía trước toa sau là $F_{T2}$.

Ước lượng: \qty{12}{N} kéo tổng cộng \qty{4}{kg}, nên gia tốc khoảng \qty{3}{m/s^2}. Mỗi sợi dây giữa các toa kéo yếu hơn \qty{12}{N}, vì nó chỉ làm nhanh dần các toa phía sau nó.

*Các vật:* trước hết cả đoàn, rồi từng toa. *Các giản đồ lực:* @fig:nla-train vẽ ba toa. Trên mỗi toa, trọng lượng và lực đẩy của đường ray cân bằng nhau, nên chỉ các lực dọc theo đường ray là đáng kể. *Các trục:* chiều dương hướng về phía trước cho cả ba toa. *Mối liên hệ:* các dây luôn căng, nên cả ba toa có cùng gia tốc $a$.

*Giải.* Với cả đoàn, lực kéo của các dây giữa các toa là nội lực. Ngoại lực duy nhất dọc theo đường ray là $F$, nên
$$ a = \frac{F}{m_1 + m_2 + m_3} = \frac{\qty{12}{N}}{\qty{1.0}{kg} + \qty{1.5}{kg} + \qty{1.5}{kg}} = \qty{3.0}{m/s^2} . $$
Trên toa sau, lực duy nhất dọc theo đường ray là $F_{T2}$, nên
$$ F_{T2} = m_3\, a = \qty{1.5}{kg} \times \qty{3.0}{m/s^2} = \qty{4.5}{N} . $$
Toa giữa chịu $F_{T1}$ hướng về phía trước và $F_{T2}$ hướng về phía sau, nên $F_{T1} - F_{T2} = m_2\, a$, và
$$ F_{T1} = F_{T2} + m_2\, a = \qty{4.5}{N} + \qty{1.5}{kg} \times \qty{3.0}{m/s^2} = \qty{9.0}{N} . $$

Đơn vị: $\mathrm{N/kg} = \mathrm{m/s^2}$, và $\mathrm{kg \cdot m/s^2} = \mathrm{N}$.

Kiểm tra: toa đầu chưa được dùng tới, nên nó cho một phép thử miễn phí. Hợp lực lên toa đầu là $F - F_{T1} = \qty{12}{N} - \qty{9.0}{N} = \qty{3.0}{N}$, và $m_1\, a = \qty{1.0}{kg} \times \qty{3.0}{m/s^2} = \qty{3.0}{N}$, nên hai giá trị khớp nhau. Về trường hợp giới hạn, cho khối lượng của toa sau giảm về không. Khi đó $F_{T2} = m_3\, a$ cũng giảm về không, đúng như với sợi dây không kéo gì cả.
:::

::: figure fig:nla-train {fig=s14-13-train width=1}
Đoàn xe đẩy của @ex:nla-train. Phía trên: ba toa nối với nhau bằng dây, được kéo về phía trước với \qty{12}{N}. Phía dưới: giản đồ lực của mỗi toa, các lực vẽ theo cùng một tỉ lệ. Trên mỗi toa, trọng lượng và lực đẩy của đường ray cân bằng nhau. Dọc theo đường ray, hợp lực là \qty{3.0}{N} trên toa đầu và \qty{4.5}{N} trên mỗi toa còn lại.
:::

Lực kéo giảm từ \qty{12}{N} ở phía trước xuống \qty{9.0}{N} rồi \qty{4.5}{N} về phía sau. Mỗi sợi dây kéo với lực bằng khối lượng các toa phía sau nó nhân với gia tốc. Sợi dây ở đầu làm nhanh dần cả đoàn, còn sợi dây ở cuối chỉ làm nhanh dần một toa. Vì vậy trong đoàn tàu hàng dài, khớp nối ngay sau đầu máy chịu lực kéo lớn nhất.

## Kéo ở đầu nào

Kéo cặp vật liên kết ở đầu nào thì có khác gì không? @ex:trd-blocks đã trả lời câu này cho hai khối đẩy lên nhau. @fig:nla-two-blocks làm cùng phép thử đó với sợi dây. Hai khối \qty{3.0}{kg} và \qty{1.0}{kg} đặt trên mặt bàn nhẵn, nối với nhau bằng sợi dây nhẹ, và bàn tay kéo với \qty{6.0}{N}.

Gia tốc là $a = \qty{6.0}{N} / \qty{4.0}{kg} = \qty{1.5}{m/s^2}$ trong cả hai cách, nhưng lực kéo của dây thay đổi. Kéo khối lớn thì dây chỉ làm nhanh dần khối nhỏ, nên dây kéo với $\qty{1.0}{kg} \times \qty{1.5}{m/s^2} = \qty{1.5}{N}$. Kéo khối nhỏ thì dây làm nhanh dần khối lớn, nên dây kéo với $\qty{3.0}{kg} \times \qty{1.5}{m/s^2} = \qty{4.5}{N}$. Sợi dây yếu có thể chịu được trong cách thứ nhất mà đứt trong cách thứ hai.

::: figure fig:nla-two-blocks {fig=s14-13-two-blocks width=0.9}
Hai khối nối bằng sợi dây trên mặt bàn nhẵn, được kéo với \qty{6.0}{N} ở một đầu. (a) Khi kéo ở khối lớn, dây kéo mỗi khối với \qty{1.5}{N}. (b) Khi kéo ở khối nhỏ, dây kéo với \qty{4.5}{N}. Gia tốc là \qty{1.5}{m/s^2} trong cả hai trường hợp.
:::

## Dây chỉ có thể kéo

Sợi dây kéo dọc theo chính nó, về phía giữa dây, và nó không thể đẩy. Đẩy toa sau của đoàn về phía trước, và các dây bị chùng. Khi đó toa sau tự nhanh dần một mình, cho tới khi nó đâm vào toa giữa. Mối liên hệ ở bước 5 chỉ đúng khi mỗi sợi dây còn căng. Thanh cứng hay lực đẩy giữa hai mặt thì có thể đẩy, nên thanh cứng cũng làm rơ moóc chậm lại được.

Phương pháp của mục này dùng thêm ba điều kiện. Các dây nhẹ, nên lực kéo như nhau ở hai đầu mỗi dây. Sợi xích nặng cần hợp lực để làm nhanh dần chính khối lượng của nó, nên lực kéo của xích giảm dần dọc theo chiều dài. Đường ray nhẵn, nên các lực duy nhất dọc theo nó là lực kéo của các dây. Nếu có ma sát, mỗi toa có thêm một lực trên giản đồ (@sec:frc-friction). Đường ray nằm ngang, nên trọng lượng không có thành phần dọc theo nó. Trên mặt dốc, một phần trọng lượng của mỗi toa hướng dọc theo đường ray (@sec:frc-slope-parts).

::: check chk:nla-connected
1. Điều gì làm hai vật thành hệ vật liên kết? Nêu hai loại liên kết.
2. Vì sao lực kéo của các dây giữa các toa không có mặt trong định luật 2 Newton cho cả đoàn?
3. Bỏ toa sau của @ex:nla-train và kéo với cùng \qty{12}{N}. Tìm gia tốc và lực kéo của sợi dây duy nhất giữa hai toa.
4. Ở @fig:nla-two-blocks, vì sao dây kéo mạnh hơn khi bàn tay kéo khối nhỏ?
5. Bàn tay đẩy toa sau của @ex:nla-train về phía trước với \qty{12}{N}. Các dây ra sao, và lúc đầu gia tốc của toa sau bằng bao nhiêu?
:::
