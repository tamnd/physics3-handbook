---
title: Phương pháp cho mọi bài toán
source: content/S14-motion-and-newtons-laws/13-laws-at-work/01-nla-method.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Cái xô treo trên dây, đoàn xe đẩy đồ chơi và hai chai vắt qua thanh tròn trông như ba bài toán mới. Thật ra chúng là một bài toán: vài vật, các lực tác dụng lên mỗi vật, và định luật 2 Newton cho mỗi vật. Mục này biến năm bước của @sec:snd-method thành một phương pháp cho bao nhiêu vật cũng được. Mục cũng cho hai cách thử câu trả lời trước khi bạn tin nó.

## Bảy bước

Phương pháp của @sec:snd-method dùng cho một vật. Trong chương này các vật đi theo cặp hay theo bộ ba, nối với nhau bằng dây, nên phương pháp cần thêm hai bước. Một bước nối các vật với nhau, và bước cuối kiểm tra câu trả lời. @fig:nla-method trình bày bảy bước thành sơ đồ khối, với cái xô của @ex:nla-bucket ở mỗi bước.

1. *Các vật.* Hãy nói rõ bạn xét những vật nào. Mỗi vật có gia tốc riêng thì có giản đồ lực riêng.
2. *Các giản đồ lực.* Vẽ giản đồ lực của mỗi vật, như ở @sec:trd-fbd. Gọi tên mỗi lực bằng vật tác dụng lực đó: sợi dây, Trái Đất (trọng lượng) hay mặt bàn.
3. *Các trục.* Cho mỗi vật một trục dọc theo chuyển động của chính nó. Hướng trục theo chiều mà bạn đoán vật sẽ chuyển động.
4. *Định luật 2 Newton.* Với mỗi vật, cộng các lực có dấu dọc theo trục của nó và viết $F_\text{net} = ma$ (@eq:snd-second-law). Các lực vuông góc với trục cân bằng nhau khi vật vẫn nằm trên bề mặt của nó.
5. *Mối liên hệ.* Viết ra những gì các vật có chung. Sợi dây không giãn và luôn căng cho các vật gia tốc cùng độ lớn. Dây nhẹ vắt qua ròng rọc nhẹ và trơn có lực căng như nhau ở hai đầu (@sec:spr-tension).
6. *Giải.* Lúc này số phương trình bằng số ẩn. Giải chúng để tìm gia tốc trước, rồi tới các lực.
7. *Kiểm tra.* Thử câu trả lời bằng đơn vị và bằng các trường hợp giới hạn ở dưới.

Bước 3 giúp bạn đỡ công về sau: hai chai vắt qua ròng rọc chuyển động ngược chiều nhau, một chai lên và một chai xuống. Cho chai đi lên trục hướng lên, và chai đi xuống trục hướng xuống. Khi đó cả hai có cùng gia tốc dương $a$, và bước 5 chỉ là một dòng ngắn. Nếu $a$ ra số âm, các vật chuyển động theo chiều ngược lại.

::: figure fig:nla-method {fig=s14-13-method width=1 interactive=nla-method}
Bảy bước của phương pháp dưới dạng sơ đồ khối, cho cái xô của @ex:nla-bucket. Dưới mỗi bước là kết quả của bước đó cho cái xô. Hãy đi theo các mũi tên: bước kiểm tra đến sau câu trả lời, không phải trước nó.
:::

Trong hình động, bạn đi qua từng bước một và thay đổi lực kéo lên dây.

## Cái xô treo trên dây

::: example ex:nla-bucket (Kéo cái xô lên bằng dây)
Cái xô của @fig:spr-pulley có khối lượng $m = \qty{5.0}{kg}$. Xô treo dưới sợi dây nhẹ vắt qua ròng rọc nhẹ và trơn. Lúc này người kéo đầu tự do của dây xuống với \qty{60}{N}, @fig:nla-bucket. Tìm gia tốc của xô, và thời gian để xô lên cao \qty{2.0}{m} từ trạng thái đứng yên.

Dữ kiện: $m = \qty{5.0}{kg}$, lực kéo của tay $F = \qty{60}{N}$, độ cao nâng lên $\Delta x = \qty{2.0}{m}$, $g = \const{g}$. Dây và ròng rọc nhẹ, ròng rọc trơn, và lực cản của không khí quá nhỏ, có thể bỏ qua.

Ước lượng: trọng lượng khoảng \qty{50}{N}, nên hợp lực khoảng \qty{10}{N} hướng lên. Với khối lượng \qty{5}{kg}, lực này cho gia tốc khoảng \qty{2}{m/s^2}.

*Các vật:* cái xô. *Các giản đồ lực:* hai lực tác dụng lên xô, lực kéo của dây $F_T$ hướng lên và trọng lượng $mg = \qty{49.05}{N}$ hướng xuống. *Các trục:* chiều dương hướng lên, theo chiều xô sẽ chuyển động. *Định luật 2 Newton:* $F_T - mg = ma$. *Mối liên hệ:* dây truyền nguyên lực kéo của tay, nên $F_T = F = \qty{60}{N}$. *Giải:*
$$ a = \frac{F_T - mg}{m} = \frac{\qty{60}{N} - \qty{49.05}{N}}{\qty{5.0}{kg}} = \qty{2.19}{m/s^2} \approx \qty{2.2}{m/s^2} , $$
hướng lên. Xô xuất phát từ trạng thái đứng yên, nên @eq:acc-x cho $\Delta x = \frac{1}{2} a t^2$, và
$$ t = \sqrt{\frac{2\,\Delta x}{a}} = \qty{1.351}{s} \approx \qty{1.4}{s} . $$

Đơn vị: $\mathrm{N/kg} = \mathrm{m/s^2}$, và $\sqrt{\mathrm{m}/(\mathrm{m/s^2})} = \sqrt{\mathrm{s^2}} = \mathrm{s}$.

Kiểm tra: thay hai trường hợp giới hạn vào công thức của $a$. Lực kéo \qty{49.05}{N}, bằng trọng lượng, cho $a = 0$, và xô vẫn đứng yên, như ở @sec:spr-tension. Không kéo chút nào thì $a = -g$, và xô rơi tự do. Cả hai câu trả lời đều đúng.
:::

::: figure fig:nla-bucket {fig=s14-13-bucket width=1}
Cái xô của @ex:nla-bucket. (a) Một người kéo dây xuống, và xô đi lên nhanh dần. (b) Giản đồ lực của xô, các lực vẽ theo cùng một tỉ lệ. (c) Ba lực kéo khác nhau lên dây, mỗi lực kèm giản đồ của nó: hãy so sánh lực kéo của dây với trọng lượng trong mỗi giản đồ.
:::

## Các trường hợp giới hạn

Công thức có thể đúng đơn vị mà vẫn sai, nên bạn cần phép thử thứ hai. Làm sao thử một công thức mà không cần phòng thí nghiệm? Phép thử tốt nhất chỉ tốn một dòng tính. **Trường hợp giới hạn** là một giá trị của dữ kiện mà tại đó bạn biết câu trả lời không cần công thức. Thường đó là một dữ kiện bằng không, hai dữ kiện bằng nhau, hay một dữ kiện lớn hơn dữ kiện khác rất nhiều. Hãy thay giá trị đó vào công thức. Nếu nó không cho câu trả lời mà bạn đã biết, công thức sai.

Ba trường hợp giới hạn trở đi trở lại trong chương này. Khi một lực giảm về không, vật chuyển động như thể không có lực đó; chỉ còn trọng lượng, vật rơi với $a = g$ hướng xuống. Khi hai lực kéo lên vật bằng nhau và ngược chiều, gia tốc của vật bằng không. Khi một khối lượng lớn hơn các khối lượng khác rất nhiều, các khối lượng nhỏ gần như không đáng kể. Khi đó vật lớn chuyển động như thể nó đứng một mình.

Đây là trường hợp giới hạn trong thực tế: một học sinh quên trọng lượng của xô và viết $a = F_T/m$. Khi không kéo, công thức này cho $a = 0$, nên cái xô được thả ra sẽ lơ lửng trong không khí. Điều đó sai, nên công thức sai. Công thức qua được hai hay ba trường hợp giới hạn và phép thử đơn vị thường là đúng, nhưng không phải luôn luôn. Công thức không qua một trong các phép thử đó thì chắc chắn sai.

## Kiểm tra bằng đơn vị

Mỗi số hạng của một tổng phải có cùng đơn vị, và hai vế của phương trình cũng vậy. Trong $F_T - mg = ma$ mỗi số hạng tính bằng niutơn. Phương trình như $F_T = m_1 + m_2 g$ cộng khối lượng với lực, nên nó phải sai, dù các số là bao nhiêu. Cuối cùng, hãy viết đơn vị của mỗi kí hiệu trong kết quả và rút gọn. Đơn vị phải là đơn vị của đại lượng bạn cần tìm: $\mathrm{m/s^2}$ cho gia tốc, $\mathrm{N}$ cho lực, $\mathrm{s}$ cho thời gian.

## Danh sách kiểm tra

Phần lớn câu trả lời sai trong chương này đến từ vài lỗi, nên hãy đối chiếu giản đồ và phương trình với danh sách này trước khi giải.

- Mỗi mũi tên trên giản đồ đều có một vật tác dụng lực đó. Không có "lực của chuyển động" và không có lực $ma$: $ma$ là kết quả của các lực, không phải một trong số chúng (@sec:snd-law).
- Sợi dây kéo dọc theo chính nó, ra xa vật. Dây không bao giờ đẩy.
- Lực căng của dây chỉ bằng trọng lượng của vật treo dưới nó khi vật đó không có gia tốc (@sec:spr-tension).
- Dấu của mỗi lực theo trục của chính vật chịu lực đó.
- Câu trả lời có đơn vị và chiều, và độ lớn của nó hợp lí so với ước lượng của bạn.

::: check chk:nla-method
1. Nêu bảy bước của phương pháp theo thứ tự.
2. Hai chai treo trên cùng một sợi dây vắt qua ròng rọc. Vì sao trục của chúng hướng ngược chiều nhau?
3. Một học sinh tìm được $a = F_T/m$ cho cái xô của @ex:nla-bucket. Trường hợp giới hạn nào cho thấy công thức này sai?
4. Vì sao phương trình $F_T = m_1 + m_2 g$ phải sai?
5. Người kéo dây của @ex:nla-bucket với \qty{40}{N}. Xô có gia tốc theo chiều nào, và lớn bao nhiêu?
:::
