// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract MessageBoard {
    struct Message { address sender; string text; }
    Message[] public messages;

    function post(string calldata text) external {
        messages.push(Message(msg.sender, text));
    }
}