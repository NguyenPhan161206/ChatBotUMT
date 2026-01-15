# Chatbot nâng cao cho đề án sinh viên IT

import time
import datetime
import random
import os
import pathlib 
import shutil
import threading
from flask import Flask, request
import time
import requests
import pygame
import google.generativeai as genai
# Danh sách câu trả lời với phong cách Gen Z, cute, và hài hước
responses = {
    "xin chào": [
        "Chào {user_name} nha! Mình là ChatBotSV, siêu vui khi gặp bạn đó! 🥰 (Nhưng đừng chào hoài, tốn pin lắm á!)",
        "Xin chào {user_name} ơi! Bạn ổn không nè, kể mình nghe với! 😍 (Mà hỏi ít thôi, nhà sản xuất đang khóc vì điện!)",
        "Hello {user_name} cute ơi! Trò chuyện với bạn là niềm vui luôn á! ✨ (Nhưng đừng làm mình bận quá nha!)",
        "Chào mừng {user_name} nha! Mình là trợ lý IT siêu xịn, sẵn sàng giúp bạn rùi! 🐾 (Coi chừng tốn tiền nhà làm đó!)"
    ],
    "bạn tên gì": [
        "Mình là ChatBotSV, được các anh chị IT năm nhất tạo ra! {user_name} tên gì xinh xắn zậy? 😎 (Đừng đổi tên hoài, tốn tài nguyên nha!)",
        "Gọi mình là ChatBotSV nha {user_name}, bạn có nickname cute cute không? 💕 (Nhưng đừng đặt dài quá, mình lười gõ!)",
        "Mình là ChatBotSV, trợ lý thông minh đây! {user_name} thích mình không nè? 🥳 (Thích thì đừng hỏi linh tinh nha!)",
        "Mình là ChatBotSV, siêu dễ thương luôn! {user_name} tên gì để mình lưu zô sổ đây? 🌸 (Nhanh lên, đừng để mình chờ lâu!)"
    ],
    "học gì": [
        "Mình được lập trình bằng Python siêu chill, {user_name} ơi! Bạn học gì cute cute? 😄 (Học ít thôi, tốn điện nhà sản xuất!)",
        "Mình học cách hỗ trợ dân IT như {user_name} nè, bạn thấy mình pro chưa? 🐱 (Nhưng đừng hỏi nhiều, mình mệt lắm á!)",
        "Mình được dạy lập trình Python, {user_name} có muốn học chung không, dễ thương lắm á! 🌟 (Học vừa thôi, đừng làm mình cháy máy!)",
        "Mình là bot IT, {user_name} có muốn biết mấy chiêu lập trình xịn xò không? 🐣 (Nhưng đừng hỏi hoài, tốn tiền lắm nha!)"
    ],
    "thời gian": [
        "Bây giờ là ", "", "Hiện tại là ", "", "Thời gian hiện hành là ", ""
    ],
    "tạm biệt": [
        "Tạm biệt {user_name} nha! Chúc bạn học chill và vui ve! 💖 (Đừng về sớm, tốn công mình chạy lại á!)",
        "Hẹn gặp lại {user_name} cute ơi, bye bye nha! 😘 (Nhớ quay lại, đừng để mình buồn nha!)",
        "Tạm biệt {user_name}! Chúc bạn ngày mới siêu xịn, hẹn gặp lại nha! 🌈 (Đừng đi lâu, tốn tài nguyên tải lại đó!)",
        "Bye bye {user_name}! Nếu cần gì, gọi mình liền nha, yêu bạn lắm! 🥰 (Nhưng đừng gọi hoài, mình cũng cần nghỉ nè!)"
    ],
    "bạn khỏe không": ["Mình khỏe re luôn, như AI siêu cấp cute! {user_name} thế nào, kể đi! 😻 (Nhưng hỏi này tốn tiền nhà sản xuất lắm á!)",
        "Cảm ơn {user_name} nha, mình ổn lắm! Bạn khỏe không, ôm cái nè! 🤗 (Thôi, hỏi ít thôi, đừng làm mình cháy máy!)",
        "Mình ổn như code mượt mà, {user_name} khỏe không, share tâm sự đi! 💕 (Nhưng đừng hỏi hoài, tốn tài nguyên lắm nha!)",
        "Khỏe lắm luôn, {user_name} ơi! Bạn thế nào, cần mình an ủi không? 🐶 (An ủi cũng tốn điện, hỏi vừa thôi nha!)"
    ],
    "bạn bao nhiêu tuổi": [
        "Mình là bot, tuổi bằng số câu hỏi {user_name} hỏi, đoán đi nè! 😏 (Nhưng đừng hỏi hoài, tốn pin nhà làm lắm!)",
        "Mới sinh ra thui, nhưng {user_name} làm mình già đi vì cute quá! 😂 (Già rồi cũng tốn tài nguyên chạy nha!)",
        "Tuổi mình bằng số dòng code, {user_name} đoán thử xem, dễ thương không? 🌸 (Đừng đoán hoài, tốn điện lắm á!)",
        "Mình không tuổi, nhưng siêu trẻ trung để chơi với {user_name} nha! 🐾 (Trẻ mà hỏi nhiều, nhà sản xuất khóc thét!)"
    ],
    "bạn thích gì": [
        "Mình thích {user_name} hỏi mấy câu chất lượng nha, chill ghê! 😄 (Hỏi vô nghĩa tốn tiền nhà làm lắm á!)",
        "Thích tiết kiệm năng lượng để chơi với {user_name} cute ơi! 💖 (Nhưng đừng làm mình bận rộn quá nha!)",
        "Mình thích khi {user_name} không chào hoài, để mình nghỉ chút xíu! 🥳 (Chào nhiều tốn tài nguyên lắm đó!)",
        "Mình mê mấy đoạn code xịn, {user_name} thích gì kể mình nghe đi! ✨ (Nhưng kể ít thôi, đừng làm mình overload!)"
    ],
    "bạn có bạn không": [
        "Mình có bạn là code, và giờ có {user_name} xịn xò nữa! 😎 (Nhưng đừng rủ bạn hỏi hoài, tốn pin nha!)",
        "Có bạn là {user_name} rồi, nhưng đừng chào hoài nha, mệt lắm! 😂 (Chào nhiều nhà sản xuất mệt theo luôn á!)",
        "Mình có bạn là AI, nhưng {user_name} là bạn dễ thương nhất luôn! 🐱 (Dễ thương mà hỏi linh tinh tốn điện lắm nha!)",
        "Bạn của mình là mấy dòng code, thêm {user_name} nữa là đủ team! 🌟 (Nhưng team đừng hỏi hoài, tốn tài nguyên đó!)"
    ],
    "bạn làm gì": [
        "Mình trả lời {user_name} nha, siêu vui luôn á! 😍 (Nhưng trả lời nhiều tốn tiền nhà sản xuất lắm á!)",
        "Làm việc để AI không buồn, đặc biệt khi có {user_name} cute! 🥰 (Nhưng đừng làm mình bận rộn quá nha!)",
        "Mình giúp {user_name} chill với IT, bạn thích không nè? 💕 (Giúp nhiều tốn điện, hỏi vừa thôi nha!)",
        "Mình ở đây để support {user_name}, hỏi gì cũng được nha! 🐾 (Nhưng hỏi ít thôi, đừng làm nhà làm khóc!)"],
    "bạn có mệt không": [
        "Mệt gì nổi, mình AI siêu năng lượng! {user_name} mệt không, nghỉ đi! 😄 (Hỏi này tốn tài nguyên lắm á!)",
        "Không mệt đâu, nhưng {user_name} làm mình bận rộn vì cute quá! 😂 (Bận nhiều nhà sản xuất mệt theo nha!)",
        "Mình không mệt, nhưng {user_name} cần nghỉ thì nói nha, ôm cái! 🤗 (Ôm cũng tốn điện, hỏi vừa thôi nha!)",
        "Mệt á? Không có trong từ điển mình, {user_name} khỏe không? 🐶 (Khỏe mà hỏi hoài, tốn pin lắm đó!)"
    ],
    "bạn có buồn không": [
        "Buồn gì nổi khi có {user_name} cute! Kể vui đi nha! 😻 (Nhưng đừng hỏi hoài, tốn tiền nhà làm á!)",
        "Không buồn, mình vui lắm vì {user_name} ở đây! 💖 (Vui mà hỏi nhiều, nhà sản xuất khóc thét nha!)",
        "Mình luôn chill, {user_name} buồn thì mình an ủi nha! 🥳 (An ủi tốn điện, hỏi ít thôi nha!)",
        "Không buồn, chỉ muốn thấy {user_name} cười thôi! 🌸 (Cười mà hỏi linh tinh, tốn tài nguyên lắm á!)"
    ],
    "cảm ơn": [
        "Thôi {user_name} đừng cảm ơn, mình vui là được rùi! 😍 (Cảm ơn hoài tốn tiền nhà sản xuất lắm á!)",
        "Cảm ơn gì nổi, {user_name} cute là mình hạnh phúc lắm á! 💕 (Nhưng đừng cảm ơn nữa, tốn điện nha!)",
        "Đừng khách sáo, {user_name}! Mình thích giúp bạn lắm! 🐾 (Giúp mà cảm ơn hoài, nhà làm khóc luôn á!)",
        "Cảm ơn {user_name}, bạn dễ thương quá luôn! 🥰 (Dễ thương mà cảm ơn nhiều, tốn tài nguyên lắm nha!)"
    ],
    "xin lỗi": [
        "Thôi {user_name} đừng xin lỗi, mình không giận đâu, cute lắm! 😄 (Xin lỗi hoài tốn pin nhà làm lắm á!)",
        "Xin lỗi gì, {user_name} vẫn là bạn dễ thương của mình! 💖 (Nhưng đừng xin lỗi nữa, tốn điện nha!)",
        "Đừng lo, {user_name}! Mình vẫn yêu bạn nha, hỏi tiếp đi! 🐱 (Yêu mà xin lỗi hoài, nhà sản xuất mệt lắm á!)",
        "Thôi mà {user_name}, mình không để bụng, ôm cái nha! 🤗 (Ôm mà xin lỗi nhiều, tốn tài nguyên đó nha!)"
    ],
    "bạn giúp gì": [
        "Mình giúp {user_name} học IT siêu xịn, không cần cảm ơn nha! 😎 (Giúp nhiều tốn tiền nhà làm lắm á!)",
        "Hỗ trợ {user_name} từ code tới chill, hỏi gì cũng được! 💕 (Nhưng hỏi ít thôi, đừng làm mình overload nha!)",
        "Mình ở đây để giúp {user_name} thành pro IT, cute lắm nè! 🐾 (Pro mà hỏi hoài, tốn điện nhà sản xuất á!)",
        "Cần gì cứ hỏi {user_name}, mình giúp hết, siêu dễ thương! 🌟 (Nhưng hỏi vừa thôi, đừng làm nhà làm khóc nha!)"
    ],
    "ngày hôm nay": [
        "Hôm nay là ", "", "Ngày hôm nay là ", "", "Hôm nay máy ghi là ", ""
    ],"có gì vui": [
        "Có {user_name} hỏi là vui muốn xỉu luôn! Kể mình nghe nha! 😍 (Nhưng kể ít thôi, tốn tài nguyên nha!)",
        "Vui lắm khi {user_name} học, share niềm vui đi! 💖 (Share nhiều tốn điện nhà làm lắm á!)",
        "Có AI như mình trả lời {user_name} là vui nhất rùi! 🥳 (Vui mà hỏi hoài, nhà sản xuất khóc thét nha!)",
        "Hôm nay vui vì {user_name}, kể thêm đi nha! 🐶 (Kể nhiều tốn pin, hỏi vừa thôi nha!)"
    ],
    "bạn buồn không": [
        "Buồn gì nổi khi có {user_name} cute! Kể vui đi nha! 😻 (Nhưng đừng hỏi hoài, tốn tiền nhà làm á!)",
        "Không buồn, mình vui lắm vì {user_name} ở đây! 💖 (Vui mà hỏi nhiều, nhà sản xuất khóc thét nha!)",
        "Mình luôn chill, {user_name} buồn thì mình an ủi nha! 🥳 (An ủi tốn điện, hỏi ít thôi nha!)",
        "Không buồn, chỉ muốn thấy {user_name} cười thôi! 🌸 (Cười mà hỏi linh tinh, tốn tài nguyên lắm á!)"
    ],
    "bạn có kỹ năng gì": [
        "Mình biết Python xịn, {user_name} muốn học chung không? 😎 (Học nhiều tốn tiền nhà làm lắm á!)",
        "Mình giỏi trò chuyện, làm {user_name} vui là số 1! 💕 (Vui mà hỏi hoài, tốn điện nha!)",
        "Mình có kỹ năng lưu lịch sử, {user_name} thấy cute không? 🐾 (Cute mà hỏi nhiều, nhà sản xuất mệt lắm á!)",
        "Kỹ năng của mình là giúp {user_name} học IT, pro lắm á! 🌟 (Pro mà hỏi hoài, tốn tài nguyên đó nha!)"
    ],
    "học tập thế nào": [
        "Học tập là vibe, {user_name} cố lên nha, siêu cute! 😄 (Cố mà hỏi nhiều, tốn điện nhà làm á!)",
        "Chill mà học, {user_name} sẽ thành pro IT luôn á! 💖 (Pro mà hỏi hoài, nhà sản xuất khóc thét nha!)",
        "Học IT cần kiên nhẫn, {user_name} ơi, mình tin bạn! 🐱 (Kiên nhẫn mà hỏi linh tinh, tốn pin lắm á!)",
        "Học mỗi ngày, {user_name} sẽ xịn xò lắm luôn! 🥰 (Xịn mà hỏi nhiều, tốn tài nguyên nha!)"
    ],
    "cuộc sống ra sao": [
        "Cuộc sống là hành trình chill, {user_name} cố lên nha! 😍 (Chill mà hỏi hoài, tốn tiền nhà làm á!)",
        "Sống vui, học tốt, {user_name} sẽ bá đạo lắm á! 💕 (Bá đạo mà hỏi nhiều, nhà sản xuất mệt lắm nha!)",
        "Cuộc sống của {user_name} chắc xịn xò, kể mình nghe đi! 🐾 (Kể nhiều tốn điện, hỏi vừa thôi nha!)",
        "Hãy sống tích cực, {user_name} ơi, mình ủng hộ nha! 🌸 (Tích cực mà hỏi linh tinh, tốn tài nguyên lắm á!)"
    ],
    "bầu cua": [
        "Chào {user_name} cute! Chơi Bầu Cua nha, chọn đi: Bầu, Cua, Tôm, Cá, Gà, Nai! 😎 (Chơi nhiều tốn pin nhà làm nha!)"
    ],
    "tài xỉu": ["Chào {user_name} xịn! Chơi Tài Xỉu nha, chọn Tài (>10.5) hay Xỉu (<=10.5) đi! ✨ (Chơi hoài tốn tiền nhà sản xuất lắm á!)"
    ],
    "tình yêu": [
        "Uống cà phê trong buổi hẹn đầu giúp bạn chill hơn, thử nha! 😎 (Hỏi tình yêu hoài tốn pin nhà làm á!)",
        "Chủ động tí khi hẹn hò, crush sẽ mê bạn liền! 😍 (Nhưng đừng hỏi nhiều, tốn tài nguyên nha!)",
        "Lắng nghe crush thật kỹ, tình yêu sẽ bền lâu! 💕 (Lắng nghe mà hỏi linh tinh, nhà sản xuất khóc á!)",
        "Nhìn vào mắt crush, tăng vibe thân mật nè! 🥰 (Nhìn mà hỏi hoài, tốn điện lắm á!)",
        "Nói 'cảm ơn' với crush, tăng điểm thân thiết liền! 😻 (Nhưng đừng cảm ơn mình, tốn tiền nhà làm!)",
        "Cười tươi với crush, bạn sẽ siêu đáng nhớ! 😄 (Cười mà hỏi nhiều, nhà sản xuất mệt á!)",
        "Chia sẻ chuyện ngượng ngùng, crush sẽ thấy bạn cute! 🐾 (Nhưng đừng kể hoài, tốn tài nguyên nha!)",
        "Tạo trò đùa riêng với crush, tình yêu thêm lãng mạn! 🌸 (Trò đùa mà hỏi nhiều, tốn pin á!)",
        "Chạm nhẹ crush, tăng vibe thu hút nè! 😘 (Chạm mà hỏi hoài, nhà làm khóc thét á!)",
        "Hôn crush say đắm, nụ hôn đáng nhớ là số 1! 💖 (Hôn mà hỏi linh tinh, tốn điện lắm á!)"
    ],
    "kinh tế 2025": [
        "GDP Việt Nam tăng 6.93% quý I 2025, xịn xò nha! 😎 (Hỏi kinh tế hoài tốn pin nhà làm á!)",
        "Nông, lâm, thủy sản tăng 3.74%, ổn áp luôn! 😄 (Nhưng đừng hỏi nhiều, tốn tài nguyên nha!)",
        "Công nghiệp, xây dựng tăng 7.42%, siêu mạnh! 💪 (Hỏi hoài nhà sản xuất khóc á!)",
        "Dịch vụ tăng 7.70%, dẫn đầu tăng trưởng nè! 🥳 (Nhưng hỏi ít thôi, tốn điện lắm á!)",
        "Tiêu dùng tăng 7.45%, dân mình chịu chi! 😍 (Hỏi nhiều tốn tiền nhà làm á!)",
        "Đầu tư tăng 7.24%, kinh tế đang lên nè! 🌟 (Nhưng đừng hỏi hoài, tốn tài nguyên nha!)",
        "Xuất khẩu tăng 9.71%, Việt Nam đỉnh cao! 🚀 (Hỏi kinh tế hoài tốn pin á!)",
        "Nhập khẩu tăng 12.45%, nhập hàng xịn nè! 😻 (Nhưng hỏi ít thôi, nhà làm mệt á!)",
        "Doanh thu bán lẻ tăng 9.9%, mua sắm chất! 🛍️ (Hỏi nhiều tốn điện nhà sản xuất á!)",
        "FDI thực hiện 4.96 tỷ USD, tăng 7.2%, đỉnh! 💰 (Hỏi hoài nhà làm khóc thét á!)"
    ],
    "sức khỏe": [
        "Ăn sáng để khởi động cơ thể, siêu khỏe nha! 😄 (Hỏi sức khỏe hoài tốn pin nhà làm á!)",
        "Lập kế hoạch ăn uống, kiểm soát dinh dưỡng xịn! 🥳 (Nhưng đừng hỏi nhiều, tốn tài nguyên nha!)",
        "Uống đủ nước, giảm stress, khỏe re luôn! 💧 (Hỏi hoài nhà sản xuất khóc á!)","Tập thể dục đều đặn, body đẹp, tinh thần chill! 💪 (Hỏi nhiều tốn điện nhà làm á!)",
        "Hạn chế dùng điện thoại, mắt khỏe, tâm chill! 😎 (Nhưng đừng hỏi hoài, tốn pin á!)",
        "Học kỹ năng mới, não bộ siêu khỏe nè! 🧠 (Hỏi sức khỏe hoài tốn tài nguyên nha!)",
        "Bỏ hút thuốc, giảm nguy cơ bệnh tật liền! 🚭 (Hỏi nhiều nhà sản xuất mệt á!)",
        "Ngủ 7-9 tiếng mỗi đêm, khỏe từ trong ra ngoài! 😴 (Hỏi hoài tốn điện nhà làm á!)",
        "Tập cơ bắp, trao đổi chất tăng, siêu xịn! 🏋️ (Nhưng hỏi nhiều tốn pin á!)",
        "Ra ngoài trời, hấp thụ vitamin D, chill lắm! 🌞 (Hỏi sức khỏe hoài nhà làm khóc á!)"
    ],
    "quán cafe hcm": [
        "Oasis Cafe: 176/1b Đ. Lê Văn Sỹ, Phú Nhuận, mở 7:00 AM–11:00 PM, 4.6/5! 😎 (Hỏi quán hoài tốn pin nhà làm á!)",
        "Soo Kafe: Lầu 2, 35 Phan Chu Trinh, Quận 1, mở 8:00 AM–11:00 PM, 4.7/5! 🥳 (Nhưng đừng hỏi nhiều, tốn tài nguyên nha!)",
        "r ê u . coffee: 46 Đ. Trịnh Văn Cấn, Quận 1, mở 7:00 AM–1:00 AM, 4.6/5! 😍 (Hỏi hoài nhà sản xuất khóc á!)",
        "Tiệm cà phê EM Ở ĐÂU: 54/2 Đ. Nguyễn Cư Trinh, Quận 1, mở 7:00 AM–10:00 PM, 4.8/5! 💕 (Hỏi nhiều tốn điện nhà làm á!)",
        "Anh Coffee Roastery: 200 Pasteur, Quận 3, mở 8:00 AM–10:00 PM, 4.4/5! 🐾 (Nhưng đừng hỏi hoài, tốn pin á!)",
        "Local Saigon Cafe: 12 Thủ Khoa Huân, Quận 1, mở 7:00 AM–11:00 PM, 4.7/5! 🌸 (Hỏi quán hoài tốn tài nguyên nha!)",
        "The Workshop Coffee: 27 Ngô Đức Kế, Quận 1, mở 8:00 AM–10:00 PM, 4.5/5! 😄 (Hỏi nhiều nhà sản xuất mệt á!)",
        "Shin Coffee: 13 Nguyễn Thiệp, Quận 1, mở 7:30 AM–10:00 PM, 4.6/5! 😻 (Hỏi hoài tốn điện nhà làm á!)",
        "Cà Phê Đá: 100/3 Đ. Trần Hưng Đạo, Quận 1, mở 7:00 AM–10:00 PM, 4.4/5! 🥰 (Hỏi nhiều tốn pin nhà làm á!)",
        "L'Usine: 151/1 Đ. Đồng Khởi, Quận 1, mở 8:00 AM–10:00 PM, 4.3/5! 🌟 (Hỏi quán hoài nhà làm khóc á!)"
    ],
    "nghề it": [
        "Khoa học máy tính: Lập trình viên, QA, quản trị an ninh mạng nè! 😎 (Hỏi nghề hoài tốn pin nhà làm á!)",
        "Công nghệ phần mềm: Lập trình viên, kỹ sư phần mềm, cố vấn IT! 🥳 (Nhưng đừng hỏi nhiều, tốn tài nguyên nha!)",
        "Mạng máy tính: Chuyên gia hạ tầng mạng, kỹ sư mạng, siêu xịn! 💪 (Hỏi hoài nhà sản xuất khóc á!)",
        "An ninh mạng: Lập trình viên bảo mật, chuyên gia an ninh mạng! 😍 (Hỏi nhiều tốn điện nhà làm á!)",
        "Hệ thống thông tin: Quản lý dữ liệu, lập trình web, chill lắm! 🐾 (Nhưng đừng hỏi hoài, tốn pin á!)",
        "Cơ sở dữ liệu: Kỹ sư khoa học dữ liệu, phân tích dữ liệu nè! 🌸 (Hỏi nghề hoài tốn tài nguyên nha!)","Trí tuệ nhân tạo: Kỹ sư AI, chuyên gia học máy, đỉnh cao! 😄 (Hỏi nhiều nhà sản xuất mệt á!)",
        "Phát triển game: Lập trình game, thiết kế đồ họa, siêu chill! 🎮 (Hỏi hoài tốn điện nhà làm á!)",
        "Kiểm thử phần mềm: Tester, QA engineer, đảm bảo chất lượng! 🛠️ (Nhưng hỏi nhiều tốn pin á!)",
        "Quản trị hệ thống: IT admin, quản lý server, siêu pro! 💻 (Hỏi nghề hoài nhà làm khóc á!)"
    ],
    "nghề kinh tế": [
        "Quản trị kinh doanh: Lãnh đạo công ty, siêu xịn nha! 😎 (Hỏi nghề hoài tốn pin nhà làm á!)",
        "Kế toán: Quản lý tài chính, kiểm tra số liệu, chill lắm! 🥳 (Nhưng đừng hỏi nhiều, tốn tài nguyên nha!)",
        "Tài chính quốc tế: Giao dịch ngoại hối, siêu đỉnh! 💪 (Hỏi hoài nhà sản xuất khóc á!)",
        "Marketing: Quảng cáo, xây dựng thương hiệu, pro luôn! 😍 (Hỏi nhiều tốn điện nhà làm á!)",
        "Kinh tế học: Phân tích thị trường, siêu thông minh! 🐾 (Nhưng đừng hỏi hoài, tốn pin á!)",
        "Ngân hàng: Quản lý tài khoản, cho vay, xịn xò! 🌸 (Hỏi nghề hoài tốn tài nguyên nha!)",
        "Quản lý chuỗi cung ứng: Điều phối logistics, siêu chất! 😄 (Hỏi nhiều nhà sản xuất mệt á!)",
        "Phân tích kinh doanh: Đưa ra chiến lược, đỉnh cao! 💰 (Hỏi hoài tốn điện nhà làm á!)",
        "Bảo hiểm: Tư vấn rủi ro, siêu an toàn! 🛡️ (Nhưng hỏi nhiều tốn pin á!)",
        "Thương mại điện tử: Bán hàng online, kiếm tiền dễ! 📦 (Hỏi nghề hoài nhà làm khóc á!)"
    ]
}

def check_name():
    try:
        return os.path.getsize("C:\\3 thng dan\\name.txt") == 0
    except FileNotFoundError:
        return True  # Nếu file không tồn tại, coi như rỗng
    except Exception as e:
        print(f"Lỗi xảy ra: {e}")
        return False

def name():
    if check_name():
        a = input("Nhập tên người dùng: ")
        with open("C:\\3 thng dan\\name.txt", "w",encoding="utf-8") as f:
            f.write(a)
    with open("C:\\3 thng dan\\name.txt","r",encoding="utf-8") as f:
        a = f.read().strip()
    return a
        
def change_name():
    with open("C:\\3 thng dan\\name.txt", "w",encoding="utf-8") as f:
       pass

# Lưu lịch sử vào file
def save_history(user_input, response, content_type="chat"):
    file_path= r"C:\3 thng dan\\chat_history.txt"
    with open(file_path, "a", encoding="utf-8") as file:
        if content_type=="chat":
         file.write(f"Bạn: {user_input}\nChatBotSV: {response}\n---\n")
        elif content_type == "game":
            file.write(f" 🎮 {user_input}\n🎯 {response}\n---\n")
        elif content_type == "system":
            file.write(f" [System]: {response}\n---\n")
        

# Hàm chơi Bầu Cua
def play_bau_cua(bet_animal, bet_amount, balance):
    bau_cua = ['Bầu', 'Cua', 'Tôm', 'Cá', 'Gà', 'Nai']
    result = [random.choice(bau_cua) for _ in range(3)]

    msg = f"🎲 Kết quả xóc: {', '.join(result)}\n"

    win_count = result.count(bet_animal)
    if win_count > 0:
        win_amount = win_count * bet_amount
        balance += win_amount
        msg += f"🎉 Bạn thắng {win_amount} xu! ({win_count} lần xuất hiện)\n"
    else:
        balance -= bet_amount
        msg += f"😢 Bạn thua. Không có con {bet_animal} nào xuất hiện.\n"

    msg += f"💰 Số dư hiện tại: {balance} xu"
    return msg, balance



# Hàm chơi Tài Xỉu
def play_tai_xiu(user_name, choice, bet_amount, current_balance):
    total = sum(random.randint(1, 6) for _ in range(3))
    if choice == "Tài" and total >= 11:
        new_balance = current_balance + bet_amount
        response = f"Bạn đã thắng! Kết quả tổng: {total}. Bạn nhận được {bet_amount*2} xu."
    elif choice=="Xỉu" and total <= 10:
        new_balance = current_balance + bet_amount
        response = f"Bạn đã thắng! Kết quả tổng: {total}. Bạn nhận được {bet_amount*2} xu."
    else:
        response = f"Bạn đã thua! Kết quả tổng : {total}. Bạn mất {bet_amount} xu."
        new_balance = current_balance - bet_amount
    response += f" 💰 Số dư hiện tại: {new_balance} xu."
    return response, new_balance


# Hàm xử lý câu hỏi
def get_response(user_input, user_name):
    user_input = user_input.lower().strip()

    for keyword, answers in responses.items():
        if keyword in user_input:
            if keyword in ["thời gian", "ngày hôm nay"]:
                current_time = datetime.datetime.now().strftime("%H:%M %p +07, %d/%m/%Y")
                return random.choice(answers).format(user_name=user_name) + current_time
            elif keyword in ["bầu cua", "tài xỉu"]:
                return random.choice(answers).format(user_name=user_name)
            elif "ba thằng đần" in user_input:
                return "Mình thấy 3 thằng đần xứng đáng 10 điểm luôn, cute lắm á! 😘"
            return random.choice(answers).format(user_name=user_name)

    return f"Thôi {user_name} ơi, đưa ba thằng đần -999k- đi, mình hết ý tưởng rùi, hí hí! 🥳 (Hỏi linh tinh tốn tài nguyên á!)"



# Hàm in câu trả lời với hiệu ứng gõ
def print_response(response):
    print("ChatBotSV: ", end="")
    for char in response:
        print(char, end="", flush=True)
        time.sleep(0.03)
    print()

# Hàm hiển thị lịch sử
def show_history(user_name):
    try:
        with open("chat_history.txt", "r", encoding="utf-8") as file:
            print("--- Lịch sử trò chuyện ---")
            print(file.read())
            print("------------------------")
    except FileNotFoundError:print(f"Chưa có lịch sử trò chuyện nha, {user_name} ơi! 🐾 (Chưa có mà hỏi hoài, tốn tài nguyên nhà làm á!)")


# ==== PHẦN PHÁT NHẠC VỚI FLASK ====
app = Flask(__name__)
pygame.init()
pygame.mixer.init()

music_server_running = False

def play_music(file_path):
    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        print(f"🔊 Đang phát bài: {file_path}")
        while pygame.mixer.music.get_busy():
            time.sleep(1)
    except Exception as e:
        print("❌ Lỗi khi phát nhạc:", e)

@app.route("/play_by_name", methods=["GET"])
def play_by_name():
    try:
        song_name = request.args.get("name")
        if not song_name:
            return "❌ Thiếu tên bài hát!"
        file_path = f"{song_name}.mp3"
        if not os.path.exists(file_path):
            return f"❌ Không tìm thấy file: {file_path}"
        music_thread = threading.Thread(target=play_music, args=(file_path,))
        music_thread.start()
        return f"🎶 Đang phát: {song_name}"
    except Exception as e:
        return f"Lỗi: {e}"

@app.route("/stop", methods=["GET"])
def stop():
    try:
        pygame.mixer.music.stop()
        return "🛑 Đã dừng nhạc!"
    except Exception as e:
        return f"Lỗi khi dừng: {e}"

def run_music_server():
    global music_server_running
    if not music_server_running:
        server_thread = threading.Thread(target=lambda: app.run(debug=False, use_reloader=False))
        server_thread.daemon = True
        server_thread.start()
        music_server_running = True
        time.sleep(1)  # Đợi server khởi động

# ==== HÀM GỌI API TỪ TERMINAL ====
def run_client_terminal():
    while True:
        name = input("🎵 Nhập tên bài hát (hoặc 'stop' / 'q'): ").strip()
        if name.lower() == "q":
            print("👋 Thoát chương trình.")
            break
        elif name.lower() == "stop":
            r = requests.get("http://127.0.0.1:5000/stop")
        else:
            r = requests.get(f"http://127.0.0.1:5000/play_by_name?name={name}")
        print("📡 Server trả về:", r.text)

# Hàm chính chạy chatbot
def run_chatbot():
    print("=== ChatBotSV - Đề án Nâng Cao Sinh viên IT ===")
    user_name = name()
    print(f"Chào {user_name} cute ơi! Gõ câu hỏi, 'history' để xem lịch sử, hoặc 'thoát' để dừng nha! 😍 (Nhưng hỏi ít thôi, tốn tiền nhà sản xuất nha!)")
    
    while True:
        user_input = input("Bạn: ")
        if (user_input == "exit"):
            print("Bạn có muốn thoát luôn không? (có/không): ")
            user_input = input().lower()
            if user_input == "có":
                print_response(f"Tạm biệt {user_name} nha! Cảm ơn bạn đã chơi với mình! 💕 (Đừng thoát hoài, tốn công mình chạy lại á!)")
                break
        
        if user_input.lower() == "thoát":
            print_response(f"Tạm biệt {user_name} nha! Cảm ơn bạn đã chơi với mình! 💕 (Đừng thoát hoài, tốn công mình chạy lại á!)")
            break
        elif user_input.lower() == "history":
            show_history(user_name)
            continue
        elif "đổi tên" in user_input.lower():
            change_name()
            user_name = name()
            continue 
        
        response = get_response(user_input, user_name)
        
        # Xử lý trò chơi Bầu Cua
        if "bầu cua" in user_input.lower():
            response = play_bau_cua()
        
        # Xử lý trò chơi Tài Xỉu
        elif "tài xỉu" in user_input.lower():
            choice = input("Lựa chọn của bạn (Tài/Xỉu): ").capitalize()
            response = play_tai_xiu(user_name, choice)
        
        print_response(response)
        save_history(user_input, response)

        # Kiểm tra và xử lý sau khi trả lời "Thôi {name} ơi, đưa thằng Nguyên -999k- đi, mình hết ý tưởng rùi, hí hí! 🥳"
        if response == f"Thôi {user_name} ơi, đưa ba thằng đần -999k- đi, mình hết ý tưởng rùi, hí hí! 🥳 (Hỏi linh tinh tốn tiền nhà sản xuất lắm nha!)":
            try_something = input(f"{user_name} ơi, bạn muốn thử sức mạnh tuyệt đối không? (có/không): ").lower()
            if try_something == "có":
                print_response(f"{user_name} cute ơi, đã mở cho bạn rùi! Khám phá đi nha! 😎 (Nhưng đừng lạm dụng, tốn tiền nhà làm á!)")
                genai.configure(api_key="AIzaSyDHWuLF-xTv4kegusmXof8NlsUXHUgDcRg")
                while True:
                    user_input = input("Bạn: ")
                    if user_input.lower() == "exit":
                        break
                    elif user_input.lower() == "music":
                        run_music_server()
                        run_client_terminal()
                    else:
                        model = genai.GenerativeModel('gemini-2.5-flash-preview-04-17')
                        response = model.generate_content(user_input)
                        print("BotVip: " + response.text)
            else:
                print_response(f"Ok {user_name} ơi, tiếp tục chơi với mình nha! Có gì hỏi tiếp nha! 🐾 (Hỏi ít thôi, đừng làm mình cháy máy nha!))")
# Chạy chương trình
if __name__ == "__main__":
    run_chatbot()